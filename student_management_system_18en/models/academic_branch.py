from odoo import models,fields

class AcademicBranch(models.Model):
    _name = "academic.branch"
    _description = "Academic Branch of the Student Management System"
    _inherit = ["mail.thread", "mail.activity.mixin"]

    name = fields.Char(string = "Branch Name", required = True, tracking = True)