from odoo import models,fields

class StudentManagementBranch(models.Model):
    # Model that hold the school branch.
    _name = "student.management.branch"
    _description = "for school branch"
    _inherit = ["mail.thread", "mail.activity.mixin"]

    name = fields.Char(string = "Name", help = "Name of the School Branch", required = True)
    location = fields.Char(string = "Location")
    info = fields.Char (string = "Information")
    image = fields.Binary()