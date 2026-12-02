{
    'name': 'Khan Store Landing Pages (ks_pages)',
    'version': '18.0.1.0.3',
    'category': 'Website',
    'summary': 'Custom landing pages (including /v Victory Day ceremonial gear) with WhatsApp integration',
    'depends': ['website', 'website_sale'],
    'data': [
        'views/victory_landing_templates.xml',
    ],
    'assets': {
        'web.assets_frontend': [
            'ks_pages/static/src/css/victory_landing.css',
            'ks_pages/static/src/js/victory_landing.js',
        ],
    },
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
