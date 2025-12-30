from odoo import models, fields

class LibraryMember(models.Model):
    _name = 'library.member'
    _description = 'Membre de la bibliothèque'
    _rec_name = 'name'

    name = fields.Char(
        string='Nom complet',
        required=True
    )

    member_type = fields.Selection(
        [
            ('student', 'Élève'),
            ('teacher', 'Professeur')
        ],
        string='Type',
        required=True
    )

    email = fields.Char(string='Email')
    phone = fields.Char(string='Téléphone')

    borrow_ids = fields.One2many(
        'library.borrow',
        'member_id',
        string='Emprunts'
    )
