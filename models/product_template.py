from odoo import models, fields, api
from datetime import timedelta

class ProductTemplate(models.Model):
    _inherit = 'product.template'

    is_property = fields.Boolean(string="Es Unidad GHR", default=False)
    # ASEGÚRATE DE QUE ESTE NOMBRE SEA EXACTO:
    ghr_project_id = fields.Many2one('ghr.project', string='Proyecto/Torre')
    
    # --- Migración de Campos Técnicos ---
    block = fields.Char(string='Torre/Bloque')
    floor = fields.Char(string='Nivel/Piso')
    unit_type = fields.Selection([
        ('apartment', 'Apartamento'),
        ('house', 'Casa/Villa'),
        ('penthouse', 'Penthouse'),
        ('local', 'Local Comercial')
    ], string='Tipo de Inmueble')

    area_const = fields.Float(string='Área Const. (m²)')
    area_terrace = fields.Float(string='Área Terraza (m²)')
    area_total = fields.Float(string='Área Total (m²)', compute='_compute_area_total', store=True)
    
    bedrooms = fields.Integer(string='Habitaciones')
    bathrooms = fields.Float(string='Baños')
    parking_slots = fields.Integer(string='Parqueos')

    # --- Dueños y Ventas ---
    owner_ids = fields.Many2many('res.partner', string='Propietarios')
    sold_price = fields.Monetary(string='Precio de Venta Real', currency_field='currency_id')
    
    # --- Garantía ---
    delivery_date = fields.Date(string='Fecha de Entrega')
    warranty_end_date = fields.Date(string='Vencimiento Garantía', compute='_compute_warranty', store=True)
    warranty_status = fields.Boolean(string='Garantía Válida', compute='_compute_warranty', store=True)

    @api.depends('area_const', 'area_terrace')
    def _compute_area_total(self):
        for record in self:
            record.area_total = record.area_const + record.area_terrace

    @api.depends('delivery_date')
    def _compute_warranty(self):
        for rec in self:
            if rec.delivery_date:
                rec.warranty_end_date = rec.delivery_date + timedelta(days=365)
                rec.warranty_status = fields.Date.today() <= rec.warranty_end_date
            else:
                rec.warranty_status = False