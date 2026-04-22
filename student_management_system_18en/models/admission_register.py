from odoo import models,fields,api
from odoo.exceptions import ValidationError,UserError

class AdmissionRegister(models.Model):
    _name = "admission.register"
    _description = "Admission register of the Student Management System"
    _inherit = ["mail.thread", "mail.activity.mixin"]

    name = fields.Char(string = "Name", required = True, tracking = True)
    batch = fields.Many2one("academic.batch", string = "Batch", tracking = True)
    start_date = fields.Date(related = "batch.start_date", string = "Start Date", tracking = True)
    end_date = fields.Date(related = "batch.end_date", string = "End Date", tracking = True)
    maximun_admission = fields.Float(related = "batch.maximun_unit", string = "Maximun No. of Admission", required = True, tracking = True)
    minimun_admission = fields.Float(related = "batch.minimun_unit", string = "Minimun No. of Admission", required = True, tracking = True)
    course = fields.Many2one(related = "batch.course", string = "Course", tracking = True)
    course_fees = fields.Float(related = "batch.course.subject_id.sub_price", string = "Course Fees", tracking = True)
    required_age = fields.Integer(string = "Minimun required Age(Years)", required = True, tracking = True)
    package_plan = fields.Selection(selection = [
                                    ('immediate payment', 'Immediate Payment'), ('installment payment', 'Installment Payment'),
                                    ('other payment', 'Other Payment')], tracking = True)
    company = fields.Char(string = "Company", tracking = True)
    academic_years = fields.Many2one("academic.year", string = "Academic Years")
    state = fields.Selection([('draft', 'Draft'),
                              ('confirmed', 'Confirmed'),
                              ('in_progress', 'In Progress'),
                              ('done', "Done"),
                              ('closed', "Closed"),
                              ('cancelled', 'Cancelled')],
                              string = "State", default = "draft", tracking = True)
    
    def action_submit(self):
        self.state = 'confirmed'

    def action_draft(self):
        self.state = 'draft'

    @api.constrains('required_age') 
    def _check_constrains(self):
        for record in self:
            if record.required_age <= 4:
                raise UserError("Age should not less than 4!")