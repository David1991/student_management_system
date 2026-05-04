from odoo import models,fields,api
from odoo.exceptions import UserError

class AcademicBatch(models.Model):
    _name = "academic.batch"
    _description = "Academic Batch of the Student Management System"
    _inherit = ["mail.thread", "mail.activity.mixin"]

    name = fields.Char(string = "Batch Name", required = True, tracking = True)
    start_date = fields.Date(string = "Start Date", required = True, tracking = True)
    end_date = fields.Date(string = "End Date", required = True, tracking = True)
    course = fields.Many2one("academic.course", string = "Course", tracking = True)
    code = fields.Char(related = "course.code", string = "Code", required = True, tracking = True)
    analyic_account = fields.Char(string = "Analyic Account", tracking = True)
    maximun_unit = fields.Float(related = "course.maximun_unit", string = "Maximun Unit Load", tracking = True)
    minimun_unit = fields.Float(related = "course.minimun_unit", string = "Minimun Unit Load", tracking = True)
    active = fields.Boolean(default = True)

    @api.constrains('start_date', 'end_date') 
    def _check_constrains(self):
        for record in self:
            if record.start_date > record.end_date:
                raise UserError("The Start Date cannot be greater than the End Date.")