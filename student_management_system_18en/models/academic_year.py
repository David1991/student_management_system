from odoo import models,fields

class AcademicYear(models.Model):
    _name = "academic.year"
    _description = "Academic year for student management"
    _inherit = ["mail.thread", "mail.activity.mixin"]

    name = fields.Char(string = "Academic Year", required = True, tracking = True)
    start_date = fields.Date(string = "Start Date", required = True, tracking = True)
    end_date = fields.Date(string = "End Date", required = True, tracking = True)
    structure = fields.Many2one("academic.team.structure", string = "Team Structure", tracking = True)