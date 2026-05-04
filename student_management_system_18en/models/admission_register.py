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
    # course_fees = fields.Float(related = "batch.course.total_price", string = "Course Fees", tracking = True)
    total_fees = fields.Float(related = "batch.course.total_fee", string = "Total Fees")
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
    discount = fields.Float(string = "Discount(%)", tracking = True)
    application_count = fields.Integer(string = "Applications", compute = "_compute_application_count")
    active = fields.Boolean(default=True)
    
    # For Submit Button
    def action_submit(self):
        self.state = 'confirmed'

    # Method for required age
    @api.constrains('required_age') 
    def _check_constrains(self):
        for record in self:
            if record.required_age <= 4:
                raise UserError("Age should not less than 4!")
            
    def action_open_student(self):
        self.ensure_one()
        return {
            "type" : "ir.actions.act_window",
            "res_model" : "admission",
            "domain" : [("admission_register", "=", self.name)],
            "context" : {"create" : False},
            "name" : ("Applications"),
            "view_mode" : "list,form",
        }
    
    @api.depends('name')
    def _compute_application_count(self):
        for record in self:
            invoices = self.env['admission'].search_count([
                ('admission_register', '=', record.name)
            ])
            record.application_count = invoices
            