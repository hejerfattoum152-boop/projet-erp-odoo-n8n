from odoo import api, fields, models
from odoo.exceptions import ValidationError


class VetVisit(models.Model):
    _name = 'vet.visit'
    _description = 'Visite / Rendez-vous Vétérinaire'
    _inherit = ['mail.thread']
    _order = 'date desc'

    name = fields.Char(string='Référence', default='Nouveau', readonly=True, copy=False)
    animal_id = fields.Many2one('vet.animal', string='Animal', required=True,
                                ondelete='cascade', tracking=True)
    owner_id = fields.Many2one(related='animal_id.owner_id', string='Propriétaire', store=True)
    vet_id = fields.Many2one('res.users', string='Vétérinaire',
                             default=lambda self: self.env.user, tracking=True)
    date = fields.Datetime(string='Date et heure', default=fields.Datetime.now,
                           required=True, tracking=True)
    duration = fields.Float(string='Durée', default=0.5)
    reason = fields.Char(string='Motif', required=True)
    diagnosis = fields.Text(string='Diagnostic')
    treatment = fields.Text(string='Traitement')
    state = fields.Selection([
        ('planned', 'Planifiée'),
        ('done', 'Terminée'),
        ('cancelled', 'Annulée'),
    ], string='Statut', default='planned', required=True, tracking=True)
    source = fields.Selection([('manual', 'Saisie manuelle'), ('n8n', 'Assistant IA (n8n)')],
                              string='Origine', default='manual')
    reminder_sent = fields.Boolean(string='Rappel envoyé', default=False)

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', 'Nouveau') == 'Nouveau':
                vals['name'] = self.env['ir.sequence'].next_by_code('vet.visit') or 'Nouveau'
        return super().create(vals_list)

    @api.constrains('date', 'state')
    def _check_slot_free(self):
        for rec in self:
            if rec.state == 'planned' and self.search_count([
                    ('date', '=', rec.date), ('state', '=', 'planned'), ('id', '!=', rec.id)]):
                raise ValidationError("Ce créneau est déjà réservé. Choisissez une autre heure.")

    def action_done(self):
        self.write({'state': 'done'})

    def action_cancel(self):
        self.write({'state': 'cancelled'})

    def action_reset(self):
        self.write({'state': 'planned'})
