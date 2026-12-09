{
    'name': 'Vet Vaccination',
    'version': '19.0.1.0.0',
    'author': 'Hajer',
    'category': 'Healthcare',
    'summary': 'Gestion du carnet de vaccination',
    'depends': ['base', 'vet_clinic'],  # Dépend du module de Slim !
    'data': [
        'security/ir.model.access.csv',
        'views/vaccination_views.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}