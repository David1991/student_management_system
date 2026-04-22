from odoo import models,fields

class AcademicTeam(models.Model):
    _name = "academic.team"
    _description = "Academic Team for student management system"
    _inherit = ["mail.thread", "mail.activity.mixin"]

    name = fields.Char(string = "Academic Team", required = True, tracking =True)
    year = fields.Many2one("academic.year", string = "Academic Year", tracking =True)
    start_date = fields.Date(related = "year.start_date", string = "Start Date", required = True, tracking =True)
    end_date = fields.Date(related = "year.end_date", string = "End Date", required = True, tracking =True)
    