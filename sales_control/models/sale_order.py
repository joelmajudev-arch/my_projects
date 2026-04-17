from odoo import models, fields
from odoo.exceptions import UserError

class SaleOrder(models.Model):
    _inherit = 'sale.order'

    approval_status = fields.Selection([
        ('pending', 'Pending'),
        ('approved', 'Approved')
    ], default='pending')

    def action_approve(self):
        self.approval_status = 'approved'

    def action_confirm(self):
        for rec in self:
            if rec.amount_total > 50000 and rec.approval_status != 'approved':
                raise UserError("Approval required!")
        return super().action_confirm()