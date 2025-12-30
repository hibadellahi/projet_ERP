{
    'name': 'Bibliothèque',
    'version': '1.0',
    'summary': 'Gestion complète d’une bibliothèque scolaire',
    'description': """
        Module Odoo pour gérer les livres, catégories, membres et emprunts.
        Inclut logique métier, états et relations.
    """,
    'author': 'Majda ER-RAZANI-IBOURK KHADIJA-DELLAHI HIBA',
    'category': 'Education',
    'depends': ['base', 'mail'],
    'data': [
    'views/book_views.xml',
    'views/member_views.xml',
    'views/borrow_views.xml',
    'views/category_views.xml',
    'views/menu.xml',
],
    'installable': True,
    'application': True,
}