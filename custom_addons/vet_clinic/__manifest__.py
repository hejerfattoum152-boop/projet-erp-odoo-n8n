{
    'name': 'Clinique Vétérinaire',
    'version': '19.0.1.1.0',
    'summary': 'Dossiers animaux, rendez-vous/visites et API pour les workflows n8n',
    'description': """
Module métier de gestion d'une clinique vétérinaire (ISG Sousse - Projet ERP & IA).
- Dossier animal (propriétaire, race, âge, puce, photo, historique)
- Visites / rendez-vous avec statuts, calendrier et anti double-réservation
- API sécurisée (clé X-API-Key) consommée par les workflows n8n
Développé par Slim Dawahi.
    """,
    'category': 'Services/Health',
    'author': 'Slim Dawahi',
    'depends': ['base', 'mail', 'contacts'],
    'external_dependencies': {'python': ['requests']},
    'data': [
        'security/ir.model.access.csv',
        'data/sequence.xml',
        'views/animal_views.xml',
        'views/visit_views.xml',
        'views/menus.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
