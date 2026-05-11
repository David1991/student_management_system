# -*- coding: utf-8 -*-
{
    'name': "Student Management System",

    'summary': "Short (1 phrase/line) summary of the module's purpose",

    'description': """
Long description of module's purpose
    """,

    'author': "Soe Htet",
    'website': "https://www.yourcompany.com",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Education/Education',
    'version': '0.1',

    # any module necessary for this one to work correctly
    'depends': ['base', 'mail', 'hr'],

    # always loaded
    'data': [
        'security/group.xml',
        'security/ir.model.access.csv',
        'security/security.xml',
        'data/ir_sequence_view.xml',
        'data/auto_convert_cron.xml',
        
        'views/academic_team_structure_view.xml',
        'views/academic_year_view.xml',
        'views/academic_team_view.xml',
        'views/academic_course_view.xml',
        'views/academic_subject_view.xml',

        'views/academic_batch_view.xml',
        'views/academic_department_view.xml',
        'views/academic_branch_view.xml',
        'views/teacher_view.xml',
        'views/admission_register_view.xml',

        'views/admission_view.xml',
        'views/res_partner_inherit_view.xml',
        'views/account_move_inherit_view.xml',
        'views/student_management_menu_view.xml',
        'views/student_profile_view.xml',
        
        'views/admission_search_view.xml',
        'views/admission_register_search_view.xml',
        'views/student_profile_search_view.xml',
        'views/academic_course_search_view.xml',
        'views/academic_subject_search_view.xml',

        'views/academic_batch_search_view.xml',
        
        'views/views.xml',
        'views/templates.xml',
    ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
}

