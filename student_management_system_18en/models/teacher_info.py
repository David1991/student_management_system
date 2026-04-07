from odoo import models,fields

class TeacherInfo(models.Model):
    _name = "teacher.info"
    _description = "Information of Teacher"
    _inherit = ["mail.thread", "mail.activity.mixin"]

    name = fields.Char(string = "Name")
    image = fields.Binary()
    degree = fields.Char(string = "Degree")
    phone = fields.Char(string = "Phone Number")
    mail = fields.Char(string = "Mail")
    address = fields.Char(string = "Address")