{
    'name': 'Vet Vaccination',
    'version': '19.0.1.0.0',
    'category': 'Healthcare',
    'summary': 'Gestion du carnet de vaccination',
    'depends': ['base', 'website'], # J'ai enlevé vet_clinic pour tester
    'data': [
        'security/ir.model.access.csv',
        'views/vaccination_views.xml',
        'views/website_templates.xml',
    ],
    'installable': True,
    'application': True,
}

