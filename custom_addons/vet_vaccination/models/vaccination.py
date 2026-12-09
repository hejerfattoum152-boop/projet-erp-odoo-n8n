from odoo import models, fields

class VetVaccination(models.Model):
    _name = 'vet.vaccination'
    _description = 'Carnet de vaccination'

    # On utilise 'vet.dossier' car c'est le nom du modèle créé par Slim
    animal_id = fields.Many2one('vet.dossier', string="Animal", required=True, ondelete='cascade')
    vaccine_name = fields.Char(string="Nom du vaccin", required=True)
    date_administered = fields.Date(string="Date d'administration", default=fields.Date.today)
    next_due_date = fields.Date(string="Prochaine échéance")

    _animal_vaccine_unique = models.Constraint(
        'UNIQUE(animal_id, vaccine_name)',
        'Cet animal a déjà ce vaccin enregistré.'
    )