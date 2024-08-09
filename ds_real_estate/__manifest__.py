{
    'name': 'DS Real Estate',
    'depends': [
        'base',
    ],
    'data': [
        'security/ir.model.access.csv',
        
        # The XML files need to be parsed in sequence; otherwise, the XMLid won't be found.
        'data/ds_real_estate_property_type_action.xml',
        'data/ds_real_estate_property_tag_action.xml',
        'data/ds_real_estate_properties_action.xml',  
        'data/ds_real_estate_properties_menu.xml',

        'views/ds_real_estate_properties_views.xml',
        'views/ds_real_estate_property_type_views.xml',
        'views/ds_real_estate_property_tag_views.xml',
    ],
    'application': True
}
