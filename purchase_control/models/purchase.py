from odoo import models, fields
from odoo.exceptions import UserError

class PurchaseOrder(models.Model):
    _inherit = 'purchase.order'

    approval_state = fields.Selection([
        ('draft', 'Draft'),
        ('pending', 'Pending Approval'),
        ('approved', 'Approved'),
    ], default='draft')

    def action_request_approval(self):
        for order in self:
            order.approval_state = 'pending'

    def action_approve(self):
        for order in self:
            order.approval_state = 'approved'

    def button_confirm(self):
        for order in self:
            if order.approval_state != 'approved':
                raise UserError("Purchase must be approved before confirmation!")
        return super().button_confirm()