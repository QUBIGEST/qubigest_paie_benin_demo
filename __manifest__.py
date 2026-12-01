{
    'name': 'Paie Bénin (Démo)',
    'version': '20.0.1.0.0',
    'summary': 'Démo Portfolio - Fiche de paie simplifiée pour le Bénin',
    'description': """
        Module de démonstration pour portfolio.
        Version simplifiée, sans les calculs réels CNSS / ITS.
        But : montrer la structure Odoo, les modèles, les vues et le calcul.
    """,
    'author': 'QUBIGEST™',
    'category': 'Human Resources',
    'depends': ['base'],
    'data': [
        'security/ir.access.csv',
        'views/paie_demo_views.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}