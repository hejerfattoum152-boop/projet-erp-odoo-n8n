{
    'name': 'Vet Vaccination',
    'version': '19.0.1.0.0',
    'author': 'Hajer',
    'category': 'Healthcare',
    'summary': 'Gestion du carnet de vaccination',
    'depends': ['base', 'website'],
    'data': [
        'security/ir.model.access.csv',
        'views/vaccination_views.xml',
        #'views/website_templates.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}