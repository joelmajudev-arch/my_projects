# -*- coding: utf-8 -*-
{

    'name': 'College ERP',
    'version': '19.0.1.0',
    'author': 'JM Enterprises',
    'category': 'Education',
    'summary': 'An ERP for college management',
    'description': 'College ERP system',

    'depends': ['base'],

    'installable': True,
    'application': True,
    'data': [
             "security/ir.model.access.csv",
             "views/college_student_view.xml",
             "views/college_erp_menus.xml",
             ]

}