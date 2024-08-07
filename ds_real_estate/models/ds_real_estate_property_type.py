from odoo import fields, models

class RealEstatePropertyType(models.Model):
    _name = "ds.real.estate.property.type"
    _description = "Property Type"
    _order = 'name'

    name = fields.Char('Name', required=True)
    property_ids = fields.One2many('ds.real.estate.properties', 'type_ids', string='Properties')

