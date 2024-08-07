{
    'name': 'DS Real Estate',
    'depends': [
        'base',
    ],
    'data': [
        'security/ir.model.access.csv',
        
        'data/ds_real_estate_properties_action.xml',  
        'data/ds_real_estate_properties_menu.xml',
        'data/ds_real_estate_property_type_action.xml',
        'data/ds_real_estate_property_tag_action.xml',

        'views/ds_real_estate_properties_views.xml',
        'views/ds_real_estate_property_type_views.xml',
        'views/ds_real_estate_property_tag_views.xml',
    ],
    'application': True
}
