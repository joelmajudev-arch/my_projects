from odoo import models, fields
from odoo.exceptions import UserError

class ProductTemplate(models.Model):
    _inherit = 'product.template'

    min_stock = fields.Float(string="Minimum Stock Level")

    def check_stock(self):
        for product in self:
            if product.qty_available < product.min_stock:
                raise UserError("Stock too low! Cannot proceed.")