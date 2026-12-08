from odoo import api, fields, models
from odoo.exceptions import ValidationError


class VetAnimal(models.Model):
    _name = 'vet.animal'
    _description = 'Dossier Animal'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'name'

    name = fields.Char(string="Nom de l'animal", required=True, tracking=True)
    active = fields.Boolean(default=True)
    image = fields.Image(string='Photo', max_width=512, max_height=512)
    species = fields.Selection([
        ('dog', 'Chien'),
        ('cat', 'Chat'),
        ('bird', 'Oiseau'),
        ('other', 'Autre'),
    ], string='Espèce', required=True, tracking=True)
    breed = fields.Char(string='Race')
    gender = fields.Selection([('male', 'Mâle'), ('female', 'Femelle')], string='Sexe')
    birth_date = fields.Date(string='Date de naissance')
    age = fields.Integer(string='Âge (ans)', compute='_compute_age')
    weight = fields.Float(string='Poids (kg)')
    microchip = fields.Char(string='N° de puce', copy=False)
    owner_id = fields.Many2one('res.partner', string='Propriétaire', required=True, tracking=True)
    owner_phone = fields.Char(related='owner_id.phone', string='Téléphone')
    owner_email = fields.Char(related='owner_id.email', string='E-mail')
    notes = fields.Html(string='Notes')
    visit_ids = fields.One2many('vet.visit', 'animal_id', string='Visites')
    visit_count = fields.Integer(string='Nombre de visites', compute='_compute_visit_count')

    @api.depends('birth_date')
    def _compute_age(self):
        today = fields.Date.context_today(self)
        for rec in self:
            if rec.birth_date:
                born = rec.birth_date
                rec.age = today.year - born.year - ((today.month, today.day) < (born.month, born.day))
            else:
                rec.age = 0

    @api.depends('visit_ids')
    def _compute_visit_count(self):
        for rec in self:
            rec.visit_count = len(rec.visit_ids)

    @api.constrains('birth_date')
    def _check_birth_date(self):
        today = fields.Date.context_today(self)
        for rec in self:
            if rec.birth_date and rec.birth_date > today:
                raise ValidationError("La date de naissance ne peut pas être dans le futur.")

    @api.constrains('microchip')
    def _check_microchip_unique(self):
        for rec in self:
            if rec.microchip and self.with_context(active_test=False).search_count(
                    [('microchip', '=', rec.microchip), ('id', '!=', rec.id)]):
                raise ValidationError("Ce numéro de puce est déjà enregistré pour un autre animal.")

    def action_view_visits(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Visites',
            'res_model': 'vet.visit',
            'view_mode': 'list,form',
            'domain': [('animal_id', '=', self.id)],
            'context': {'default_animal_id': self.id},
        }
