from odoo import fields, models, api

class RealEstateProperties(models.Model):
    _name = "ds.real.estate.properties"
    _description = "Real Estate Property"

    name = fields.Char('Property Name', index='trigram', required=True, translate=True)
    default_code = fields.Char('Internal Reference', index=True)
    tag_ids = fields.Many2many('ds.real.estate.property.tag', string="Tags")
    type_id = fields.Many2one(
        'ds.real.estate.property.type', 
        string="Property Type")
    owner_id = fields.Many2one('res.partner', string='Owner')
    bedroom = fields.Integer('Bedroom(s)')
    bathroom = fields.Integer('Bathroom(s)')
    sqm = fields.Float('Size (sqm)')
    floor = fields.Char('Floor')
    furnishing = fields.Selection(
        string='Furnishing',
        selection=[('no_furniture', 'No Furniture'), 
                   ('partially_furnished', 'Partially Furnished'), 
                   ('fully_furnished', 'Fully Furnished')]
    )

    is_rent = fields.Boolean('Rent')
    is_sale = fields.Boolean('Sale')

    street = fields.Char()
    street2 = fields.Char()
    zip = fields.Char(change_default=True)
    city = fields.Char()
    state_id = fields.Many2one("res.country.state", string='State', ondelete='restrict', domain="[('country_id', '=?', country_id)]")
    country_id = fields.Many2one('res.country', string='Country', ondelete='restrict')

    company_id = fields.Many2one(
        'res.company', 'Company', index=True)
    currency_id = fields.Many2one(
        'res.currency', 'Currency', compute='_compute_currency_id')
    rent_price = fields.Monetary('Rent Price', currency_field='currency_id')
    sale_price = fields.Monetary('Sale Price', currency_field='currency_id')

    rent_availability_date = fields.Date('Rent Availability Date')
    sale_availability_date = fields.Date('Sale Availability Date')
    image = fields.Image('Property Image')
    url_document= fields.Char('Extra Document URL')
    url_description = fields.Char('Extra Description URL')

    comment = fields.Html(string='Notes')

    parent_id = fields.Many2one('ds.real.estate.properties', string='Parent Property', index=True)
    child_ids = fields.One2many('ds.real.estate.properties', 'parent_id', string='Child Properties')

    property_latitude = fields.Float(string='Geo Latitude', digits=(10, 7))
    property_longitude = fields.Float(string='Geo Longitude', digits=(10, 7))
    date_localization = fields.Date(string='Geolocation Date')

    @api.depends('company_id')
    def _compute_currency_id(self):
        main_company = self.env['res.company']._get_main_company()
        for template in self:
            template.currency_id = template.company_id.sudo().currency_id.id or main_company.currency_id.id

    @api.depends_context('company')
    def _compute_cost_currency_id(self):
        env_currency_id = self.env.company.currency_id.id
        for template in self:
            template.cost_currency_id = template.company_id.currency_id.id or env_currency_id

    @api.model
    def _geo_localize(self, street='', zip='', city='', state='', country=''):
        geo_obj = self.env['base.geocoder']
        search = geo_obj.geo_query_address(street=street, zip=zip, city=city, state=state, country=country)
        result = geo_obj.geo_find(search, force_country=country)
        if result is None:
            search = geo_obj.geo_query_address(city=city, state=state, country=country)
            result = geo_obj.geo_find(search, force_country=country)
        return result

    def geo_localize(self):
        # We need country names in English below
        for property in self.with_context(lang='en_US'):
            result = self._geo_localize(property.street,
                                        property.zip,
                                        property.city,
                                        property.state_id.name,
                                        property.country_id.name)

            if result:
                property.write({
                    'property_latitude': result[0],
                    'property_longitude': result[1],
                    'date_localization': fields.Date.context_today(property)
                })
        return True
