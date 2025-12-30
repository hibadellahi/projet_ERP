from odoo import models, fields, api
from odoo.exceptions import ValidationError

class LibraryBook(models.Model):
    _name = 'library.book'
    _description = 'Livre'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _rec_name = 'name'

    name = fields.Char(string='Titre', required=True, tracking=True)
    author = fields.Char(string='Auteur')
    isbn = fields.Char(string='ISBN')
    description = fields.Text(string='Résumé')
    cover = fields.Image(string='Couverture')

    category_id = fields.Many2one(
        'school.library.category',
        string='Catégorie',
        required=True
    )

    total_copies = fields.Integer(
        string='Exemplaires totaux',
        default=1
    )

    available_copies = fields.Integer(
        string='Exemplaires disponibles',
        compute='_compute_available_copies',
        store=True
    )

    state = fields.Selection(
        [
            ('available', 'Disponible'),
            ('borrowed', 'Emprunté'),
            ('lost', 'Perdu')
        ],
        compute='_compute_state',
        store=True,
        tracking=True
    )

    borrow_ids = fields.One2many(
        'library.borrow',
        'book_id',
        string='Emprunts'
    )

    @api.depends('borrow_ids.state', 'total_copies')
    def _compute_available_copies(self):
        for book in self:
            borrowed = len(
                book.borrow_ids.filtered(lambda b: b.state in ['ongoing', 'late'])
            )
            book.available_copies = max(
                book.total_copies - borrowed,
                0
            )

    @api.depends('available_copies')
    def _compute_state(self):
        for book in self:
            if book.available_copies > 0:
                book.state = 'available'
            else:
                book.state = 'borrowed'

    @api.constrains('total_copies')
    def _check_total_copies(self):
        for book in self:
            if book.total_copies <= 0:
                raise ValidationError(
                    "Le nombre d'exemplaires doit être supérieur à zéro."
                )
