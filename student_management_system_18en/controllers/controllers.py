# -*- coding: utf-8 -*-
# from odoo import http


# class StudentManagementSystem18en(http.Controller):
#     @http.route('/student_management_system_18en/student_management_system_18en', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/student_management_system_18en/student_management_system_18en/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('student_management_system_18en.listing', {
#             'root': '/student_management_system_18en/student_management_system_18en',
#             'objects': http.request.env['student_management_system_18en.student_management_system_18en'].search([]),
#         })

#     @http.route('/student_management_system_18en/student_management_system_18en/objects/<model("student_management_system_18en.student_management_system_18en"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('student_management_system_18en.object', {
#             'object': obj
#         })

