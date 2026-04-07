# -*- coding: utf-8 -*-

# from odoo import models, fields, api


# class student_management_system_18en(models.Model):
#     _name = 'student_management_system_18en.student_management_system_18en'
#     _description = 'student_management_system_18en.student_management_system_18en'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

