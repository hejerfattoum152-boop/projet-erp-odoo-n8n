import hmac
from datetime import datetime, timedelta

from odoo import fields, http
from odoo.exceptions import ValidationError
from odoo.http import request

TZ_OFFSET = 1  # Tunisie = UTC+1 toute l'année : Odoo stocke en UTC
SLOTS = ['09:00', '10:00', '11:00', '14:00', '15:00', '16:00']


class VetClinicAPI(http.Controller):
    """API consommée par les workflows n8n. Chaque appel doit porter l'en-tête
    X-API-Key = valeur du paramètre système 'vet_clinic.api_key'."""

    # ---------- utilitaires ----------
    def _authorized(self):
        expected = request.env['ir.config_parameter'].sudo().get_param('vet_clinic.api_key')
        given = request.httprequest.headers.get('X-API-Key', '')
        return bool(expected) and hmac.compare_digest(expected, given)

    def _json(self, data, status=200):
        return request.make_json_response(data, status=status)

    def _local_to_utc(self, text):
        return datetime.strptime(text, '%Y-%m-%d %H:%M') - timedelta(hours=TZ_OFFSET)

    def _utc_to_local_str(self, dt):
        return (dt + timedelta(hours=TZ_OFFSET)).strftime('%Y-%m-%d %H:%M')

    # ---------- endpoints ----------
    @http.route('/api/vet/animal/search', type='http', auth='public', methods=['GET'], csrf=False)
    def search_animal(self, owner_email=None, name=None, **kw):
        if not self._authorized():
            return self._json({'error': 'unauthorized'}, 401)
        domain = []
        if owner_email:
            domain.append(('owner_id.email', '=ilike', owner_email))
        if name:
            domain.append(('name', 'ilike', name))
        if not domain:
            return self._json({'error': 'owner_email ou name requis'}, 400)
        animals = request.env['vet.animal'].sudo().search(domain, limit=10)
        return self._json([{'id': a.id, 'name': a.name, 'species': a.species,
                            'owner': a.owner_id.name} for a in animals])

    @http.route('/api/vet/availability', type='http', auth='public', methods=['GET'], csrf=False)
    def availability(self, date=None, **kw):
        if not self._authorized():
            return self._json({'error': 'unauthorized'}, 401)
        try:
            day = datetime.strptime(date, '%Y-%m-%d')
        except (TypeError, ValueError):
            return self._json({'error': 'date invalide (format YYYY-MM-DD)'}, 400)
        start = day - timedelta(hours=TZ_OFFSET)
        booked = request.env['vet.visit'].sudo().search([
            ('date', '>=', start), ('date', '<', start + timedelta(days=1)),
            ('state', '=', 'planned')])
        taken = {self._utc_to_local_str(v.date)[11:] for v in booked}
        return self._json({'date': date, 'free_slots': [s for s in SLOTS if s not in taken]})

    @http.route('/api/vet/visit', type='http', auth='public', methods=['POST'], csrf=False)
    def create_visit(self, **kw):
        if not self._authorized():
            return self._json({'error': 'unauthorized'}, 401)
        data = request.get_json_data() or {}
        animal = request.env['vet.animal'].sudo().browse(int(data.get('animal_id') or 0)).exists()
        if not animal:
            return self._json({'status': 'error', 'message': 'animal introuvable'}, 404)
        try:
            when = self._local_to_utc(data.get('date', ''))
        except ValueError:
            return self._json({'status': 'error', 'message': 'date invalide (YYYY-MM-DD HH:MM)'}, 400)
        try:
            visit = request.env['vet.visit'].sudo().create({
                'animal_id': animal.id,
                'date': when,
                'reason': data.get('reason') or 'Consultation',
                'vet_id': False,
                'source': 'n8n',
            })
        except ValidationError as e:
            return self._json({'status': 'error', 'message': str(e)}, 409)
        return self._json({'status': 'success', 'visit_id': visit.id, 'reference': visit.name})

    @http.route('/api/vet/visits/upcoming', type='http', auth='public', methods=['GET'], csrf=False)
    def upcoming(self, hours=24, **kw):
        if not self._authorized():
            return self._json({'error': 'unauthorized'}, 401)
        try:
            hours = int(hours)
        except ValueError:
            return self._json({'error': 'hours doit être un entier'}, 400)
        now = fields.Datetime.now()
        visits = request.env['vet.visit'].sudo().search([
            ('state', '=', 'planned'), ('reminder_sent', '=', False),
            ('date', '>=', now), ('date', '<=', now + timedelta(hours=hours))])
        return self._json([{
            'id': v.id, 'reference': v.name, 'date': self._utc_to_local_str(v.date),
            'animal': v.animal_id.name, 'owner': v.owner_id.name,
            'owner_email': v.owner_id.email or '', 'owner_phone': v.owner_id.phone or '',
            'reason': v.reason,
        } for v in visits])

    @http.route('/api/vet/visit/<int:visit_id>/reminder', type='http', auth='public',
                methods=['POST'], csrf=False)
    def mark_reminder(self, visit_id, **kw):
        if not self._authorized():
            return self._json({'error': 'unauthorized'}, 401)
        visit = request.env['vet.visit'].sudo().browse(visit_id).exists()
        if not visit:
            return self._json({'status': 'error', 'message': 'visite introuvable'}, 404)
        visit.write({'reminder_sent': True})
        visit.message_post(body="Rappel automatique envoyé via n8n.")
        return self._json({'status': 'success'})
