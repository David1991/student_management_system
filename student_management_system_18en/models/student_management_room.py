from odoo import models,fields

class StudentManagementRoom(models.Model):
    _name = "student.management.room"
    _description = "room type for student management"
    _inherit = ["mail.thread", "mail.activity.mixin"]

    name = fields.Char(string = "Name")
    image = fields.Binary()
    no_student = fields.Integer()
    branch_id = fields.Many2one('student.management.branch')
    branch_id1 = fields.Many2many('student.management.branch')