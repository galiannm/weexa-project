from odoo import fields, models

class RealEstateProperties(models.Model):
    _name = "ds.real.estate.properties"
    _description = "Real Estate Property"

    title = fields.Char('Property Title')
    description = fields.Char('Description')
    tag_ids = fields.Many2many('ds.real.estate.property.tag', string="Tags")
    type_ids = fields.Many2one(
        'ds.real.estate.property.type', 
        string="Property Type", 
        required=True)
    owner_ids = fields.Many2one('res.partner', string='Owner', required=True)

    is_rent = fields.Boolean('Rent')
    is_sell = fields.Boolean('Sell')
    address = fields.Char('Address')
    rent_price = fields.Float('Rent Price')
    sell_price = fields.Float('Sell Price')
    availability_date = fields.Date('Availability Date')
    image = fields.Image('Property Image')
    additional_document_link = fields.Char('Additional Document')
    additional_property_description_link = fields.Char('Additional Description')



