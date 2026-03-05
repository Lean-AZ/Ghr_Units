{
    'name': 'GHR Units',
    'version': '1.1',
    'summary': 'Gestión de Unidades Inmobiliarias y Post-Venta GHR',
    'category': 'Services/Helpdesk',
    'author': 'Leandro Dev',
   
"depends": ["base", "helpdesk", "product", "project", "mail"],
    'data': [
        'security/ir.model.access.csv',     
        'data/ir_sequence_data.xml',        
        'data/helpdesk_stage_data.xml', 
        'data/mail_template_data.xml',    
        'views/menus_views.xml',   
        'views/ghr_project_views.xml',          
        'views/product_template_views.xml',  
        'views/helpdesk_ticket_views.xml',   
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3', 
}