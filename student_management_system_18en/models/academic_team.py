from odoo import models,fields

class AcademicTeam(models.Model):
    _name = "academic.team"
    _description = "Academic Team for student management system"
    _inherit = ["mail.thread", "mail.activity.mixin"]

    name = fields.Char(string = "Academic Team", required = True, tracking =True)
    start_date = fields.Date(string = "Start Date", required = True, tracking =True)
    end_date = fields.Date(string = "End Date", required = True, tracking =True)
    year = fields.Char(string = "Academic Year", required = True, tracking =True)