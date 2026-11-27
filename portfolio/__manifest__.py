{
    'name': "Portfolio",

    'summary': "Manage and showcase our IT projects",

    'description': """
Adds an IT Projects section where internal users can record project details,
tags, categories, screenshots, descriptions, social links, and project URLs.
    """,

    'author': "Yuvmedia",
    'website': "https://www.yuvmedia.com",

    'category': 'Project',
    'version': '19.0.2.1.2',
    'license': 'LGPL-3',

    # any module necessary for this one to work correctly
    'depends': ['base', 'mail', 'crm'],

    # always loaded
    'data': [
        'security/portfolio_groups.xml',
        'security/ir.model.access.csv',
        'security/it_project_record_rules.xml',
        'views/views.xml',
        'views/it_project_views.xml',
        'views/crm_lead_views.xml',
        'views/templates.xml',
    ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
}

