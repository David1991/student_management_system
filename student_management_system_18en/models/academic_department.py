from odoo import models,fields

class AcademicDepartment(models.Model):
    _name = "academic.department"
    _description = "Academic Department of the Student Management System"
    _inherit = ["mail.thread", "mail.activity.mixin"]

    name = fields.Char(string = "Department Name", required = True, tracking = True)

class Department(models.Model):
    _inherit = "hr.department"