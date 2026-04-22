from odoo import models,fields

class Admission(models.Model):
    _name = "admission"
    _description = "Admission of the Student Management System"
    _inherit = ["mail.thread", "mail.activity.mixin"]

    state = fields.Selection(selection = [('draft', 'Draft'),
                                          ('submitted', 'submitted'),
                                          ('confirmed', 'Confirmed'),
                                          ('admission_confirm', 'Admission Comfirm'),
                                          ('invoice', 'Invoice'),
                                          ('done', 'Done')], default = 'draft',tracking = True)
    title = fields.Selection(selection = [('doctor', 'Doctor'),
                                          ('madam', 'Madam'),
                                          ('miss', 'Miss'),
                                          ('mister', 'Mister'),
                                          ('professor', 'Professor')],
                                          tracking = True)
    name = fields.Char(required = True, tracking = True)
    # For Admission Detail
    admission_register = fields.Many2one("admission.register", tracking = True)
    batch = fields.Many2one(related = "admission_register.batch", tracking = True)
    course = fields.Many2one(related = "admission_register.course", tracking = True)
    fees = fields.Float(related = "admission_register.course_fees", tracking = True)
    application_date = fields.Datetime(string = "Application Date", required = True, tracking = True)
    admission_date = fields.Date(string = "Admission Date", required = True, tracking = True)
    class_type = fields.Selection(selection = [('online_class', "Online Class"),
                                               ('campus', 'Campus')],
                                               tracking = True)
    fees_term = fields.Selection(related = "admission_register.package_plan", tracking = True)
    course_teacher = fields.Many2one("hr.employee", tracking = True)
    discount = fields.Float(string = "Discount")

    def action_submit(self):
        self.state = 'submitted'