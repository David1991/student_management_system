from odoo import models,fields

class AcademicTeamStructure(models.Model):
    _name = "academic.team.structure"
    _description = "Academic Team Structure for Student Mangement"
    _inherit = ["mail.thread", "mail.activity.mixin"]

    name = fields.Char(string = "Academic Team Structure", tracking = True, required = True)
    num_period = fields.Integer(string = "Number Of Period", tracking = True, required = True)