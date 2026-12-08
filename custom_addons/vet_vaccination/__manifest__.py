{
    'name': 'Vet Vaccination',
    'version': '19.0.1.0.0',
    'category': 'Services/Health',
    'summary': 'Gestion du carnet de vaccination',
    'depends': ['vet_clinic', 'website'],
    'data': [
        'security/ir.model.access.csv',
        'views/vaccination_views.xml',
        'views/website_templates.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
