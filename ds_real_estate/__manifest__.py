{
    'name': 'DS Real Estate',
    'version': '0.1',
    'summary': "Features for the Real Estate industry",
    'description': """
Contains the features for the Real Estate industry like managing properties, property types, and property tags.
    """,
    'author': "Datasabai",
    'website': "https://www.datasabai.com",
    'license': 'OEEL-1',
    'installable': True,
    'application': True,
    'auto_install': False,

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
    ]
}
