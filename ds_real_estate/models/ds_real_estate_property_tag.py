from odoo import fields, models

class RealEstatePropertyTag(models.Model):
    _name = "ds.real.estate.property.tag"
    _description = "Property Tag"
    _order = 'name'

    name = fields.Char(string='Property Tag Name', required=True)
    color = fields.Integer(string='Color')

