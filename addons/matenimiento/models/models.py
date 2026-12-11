from odoo import models, fields, api
from odoo.exceptions import ValidationError


class Matenimiento(models.Model):
    _inherit = 'maintenance.request'

    image = fields.Binary(string='Imagen antes de la tarea')
    image2 = fields.Binary(string='Imagen después de la tarea')
    lista_materiales = fields.Text(string='Lista de materiales')
    tipo_mantenimiento = fields.Selection([
        ('especial', 'Especial'),
        ('normal', 'Normal'),
    ], string='Tipo de mantenimiento', default='normal')

    line_ids = fields.One2many(
        'matenimiento.product.line', 'mantenimiento_id',
        string='Productos asociados')
    precio_total = fields.Monetary(
        string='Precio total', compute='_compute_precio_total',
        currency_field='currency_id', store=True)
    currency_id = fields.Many2one(
        'res.currency', related='company_id.currency_id', readonly=True)

    @api.depends('line_ids.subtotal')
    def _compute_precio_total(self):
        for mantenimiento in self:
            mantenimiento.precio_total = sum(mantenimiento.line_ids.mapped('subtotal'))

    @api.onchange('tipo_mantenimiento')
    def _onchange_tipo_mantenimiento(self):
        if self.tipo_mantenimiento != 'especial':
            self.line_ids = False

    @api.constrains('tipo_mantenimiento', 'line_ids')
    def _check_productos_solo_especiales(self):
        for mantenimiento in self:
            if mantenimiento.tipo_mantenimiento != 'especial' and mantenimiento.line_ids:
                raise ValidationError(
                    'Solo los mantenimientos especiales pueden tener productos asociados.')

    def action_view_matenimiento(self):
        return {
            'name': 'Mantenimientos',
            'type': 'ir.actions.act_window',
            'res_model': 'maintenance.request',
            'view_mode': 'kanban,tree,form',
            'target': 'current',
        }

    def action_view_mantenimientos_especiales(self):
        return {
            'name': 'Mantenimientos especiales',
            'type': 'ir.actions.act_window',
            'res_model': 'maintenance.request',
            'view_mode': 'tree,form',
            'domain': [('tipo_mantenimiento', '=', 'especial')],
            'context': {'search_default_sin_productos': True},
            'target': 'current',
        }

    def action_view_sin_productos(self):
        return {
            'name': 'Especiales sin productos asociados',
            'type': 'ir.actions.act_window',
            'res_model': 'maintenance.request',
            'view_mode': 'tree,form',
            'domain': [
                ('tipo_mantenimiento', '=', 'especial'),
                ('line_ids', '=', False),
            ],
            'target': 'current',
        }


class MatenimientoProductLine(models.Model):
    _name = 'matenimiento.product.line'
    _description = 'Productos necesarios para mantenimiento especial'

    mantenimiento_id = fields.Many2one(
        'maintenance.request', string='Mantenimiento',
        required=True, ondelete='cascade')
    product_id = fields.Many2one(
        'product.product', string='Producto', required=True)
    cantidad = fields.Float(string='Cantidad', default=1.0)
    precio_unitario = fields.Monetary(
        string='Precio unitario', currency_field='currency_id')
    currency_id = fields.Many2one(
        'res.currency', related='mantenimiento_id.currency_id', readonly=True)
    subtotal = fields.Monetary(
        string='Subtotal', compute='_compute_subtotal',
        currency_field='currency_id', store=True)

    @api.depends('cantidad', 'precio_unitario')
    def _compute_subtotal(self):
        for linea in self:
            linea.subtotal = linea.cantidad * linea.precio_unitario

    @api.onchange('product_id')
    def _onchange_product_id(self):
        if self.product_id:
            self.precio_unitario = self.product_id.lst_price









