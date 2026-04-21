from odoo import models,fields,api
from odoo.exceptions import ValidationError

class AdmissionRegister(models.Model):
    _name = "admission.register"
    _description = "Admission register of the Student Management System"
    _inherit = ["mail.thread", "mail.activity.mixin"]

    name = fields.Char(string = "Name", required = True, tracking = True)
    start_date = fields.Date(string = "Start Date", required = True, tracking = True)
    end_date = fields.Date(string = "End Date", required = True, tracking = True)
    maximun_admission = fields.Integer(string = "Maximun No. of Admission", required = True, tracking = True)
    minimun_admission = fields.Integer(string = "Minimun No. of Admission", required = True, tracking = True)
    course = fields.Many2one("academic.course", string = "Course", tracking = True)
    product_id = fields.Many2one("product.product", tracking = True)
    course_fees = fields.Float(related = "product_id.lst_price", string = "Course Fees", tracking = True)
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
        self.state = 'done'

    def action_draft(self):
        self.state = 'draft'

    @api.constrains('start_date', 'end_date') 
    def _check_constrains(self):
        for record in self:
            if record.start_date > record.end_date:
                raise ValidationError("The Start Date cannot be greater than the End Date.")
            if record.maximun_admission < record.minimun_admission:
                raise ValidationError("The Maximun No. of Admission cannot be less than the Minimun No. of Admission.")
            if record.required_age <= 4:
                raise ValidationError("Age should not less than 4!")