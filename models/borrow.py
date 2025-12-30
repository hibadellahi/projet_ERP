from odoo import models, fields, api
from odoo.exceptions import ValidationError
from datetime import timedelta

class LibraryBorrow(models.Model):
    _name = 'library.borrow'
    _description = 'Emprunt de livre'
    _order = 'borrow_date desc'

    book_id = fields.Many2one(
        'library.book',
        string='Livre',
        required=True
    )

    member_id = fields.Many2one(
        'library.member',
        string='Membre',
        required=True
    )

    borrow_date = fields.Date(
        string='Date d’emprunt',
        default=fields.Date.today
    )

    return_date_planned = fields.Date(
        string='Date de retour prévue'
    )

    return_date = fields.Date(
        string='Date de retour réelle'
    )

    state = fields.Selection(
        [
            ('ongoing', 'En cours'),
            ('returned', 'Retourné'),
            ('late', 'En retard')
        ],
        default='ongoing'
    )

    @api.onchange('borrow_date')
    def _onchange_borrow_date(self):
        if self.borrow_date:
            self.return_date_planned = self.borrow_date + timedelta(days=7)

    @api.constrains('book_id', 'state')
    def _check_book_available(self):
        for rec in self:
            if rec.state == 'ongoing' and rec.book_id.available_copies <= 0:
                raise ValidationError(
                    "Ce livre n'est pas disponible pour l'emprunt."
                )

    def action_return(self):
        for rec in self:
            rec.return_date = fields.Date.today()
            rec.state = 'returned'

    def check_late_books(self):
        today = fields.Date.today()
        borrows = self.search([
            ('state', '=', 'ongoing'),
            ('return_date_planned', '<', today)
        ])
        borrows.write({'state': 'late'})
