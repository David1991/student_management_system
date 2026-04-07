from odoo import models,fields

class StudentManagementCourse(models.Model):
    _name = "student.management.course"
    _description = "course for the student management"
    _inherit = ["mail.thread", "mail.activity.mixin"]

    name = fields.Char(string = "Name")
    fee = fields.Char(string = "Fee")
    duration = fields.Char(string = "Duration")
    branch_id = fields.Many2one('student.management.branch')
    image = fields.Binary()