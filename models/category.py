from odoo import models, fields

class SchoolLibraryCategory(models.Model):
    _name = 'school.library.category'
    _description = 'Catégorie de livre'
    _rec_name = 'name'

    name = fields.Char(
        string='Nom',
        required=True
    )
