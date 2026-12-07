from odoo import http
from odoo.http import request
import json

class VetVaccinationController(http.Controller):

    @http.route('/vet/api/vaccines/due', type='http', auth='public', methods=['GET'], csrf=False)
    def get_due_vaccines(self, **kwargs):
        # Recherche les vaccins qui arrivent à échéance
        vaccinations = request.env['vet.vaccination'].sudo().search([])
        
        result = []
        for v in vaccinations:
            result.append({
                'id': v.id,
                'animal': v.animal_id.name if v.animal_id else '',
                'vaccine': v.vaccine_name,
                'due_date': str(v.next_due_date) if v.next_due_date else '',
            })
        
        return request.make_json_response(result, status=200)