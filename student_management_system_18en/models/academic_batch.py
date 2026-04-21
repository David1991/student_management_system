from odoo import models,fields

class AcademicBatch(models.Model):
    _name = "academic.batch"
    _description = "Academic Batch of the Student Management System"
    _inherit = ["mail.thread", "mail.activity.mixin"]

    name = fields.Char(string = "Batch Name", required = True, tracking = True)
    start_date = fields.Date(string = "Start Date", required = True, tracking = True)
    end_date = fields.Date(string = "End Date", required = True, tracking = True)
    course = fields.Char(string = "Course", required = True, tracking = True)
    code = fields.Char(string = "Code", required = True, tracking = True)
    analyic_account = fields.Char(string = "Analyic Account", required = True, trackinf = True)