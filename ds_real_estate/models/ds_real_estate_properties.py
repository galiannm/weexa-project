from odoo import fields, models

class RealEstateProperties(models.Model):
    _name = "ds.real.estate.properties"
    _description = "Real Estate Property"

    name = fields.Char('Property Name')
    description = fields.Html(string='Description')
    tag_ids = fields.Many2many('ds.real.estate.property.tag', string="Tags")
    type_ids = fields.Many2one(
        'ds.real.estate.property.type', 
        string="Property Type", 
        required=True)
    owner_ids = fields.Many2one('res.partner', string='Owner', required=True)
    transport_proximity = fields.Char("Proximity to Public Transport")
    bedrooms = fields.Integer('Bedroom(s)')
    bathrooms = fields.Integer('Bathroom(s)')
    sqm = fields.Float('Sqm')
    furnishing = fields.Selection(
        string='Furnishing',
        selection=[('no_furniture', 'No Furniture'), 
                   ('partially_furnished', 'Partially Furnished'), 
                   ('fully_furnished', 'Fully Furnished')]
    )

    has_garden = fields.Boolean('Garden')
    has_garage = fields.Boolean('Garage')
    has_pool = fields.Boolean('Pool')
    has_balcony = fields.Boolean("Balcony")
    has_gym = fields.Boolean('Gym')
    has_playground = fields.Boolean('Playground')
    has_car_park = fields.Boolean('Car Park')
    has_security = fields.Boolean('24h Security')

    is_rent = fields.Boolean('Rent')
    is_sell = fields.Boolean('Sell')

    street = fields.Char()
    street2 = fields.Char()
    zip = fields.Char(change_default=True)
    city = fields.Char()
    state_id = fields.Many2one("res.country.state", string='State', ondelete='restrict', domain="[('country_id', '=?', country_id)]")
    country_id = fields.Many2one('res.country', string='Country', ondelete='restrict')

    rent_price = fields.Float('Rent Price')
    sell_price = fields.Float('Sell Price')
    rent_availability_date = fields.Date('Rent Availability Date')
    sell_availability_date = fields.Date('Sale Availability Date')
    image = fields.Image('Property Image')
    url_document= fields.Char('Extra Document URL')
    url_description = fields.Char('Extra Description URL')

    comment = fields.Html(string='Notes')




