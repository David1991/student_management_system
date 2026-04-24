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
    already_student = fields.Boolean(string = "Already Student")

    # For Educational Detail
    sale_person = fields.Char(string = "Sale Team Person", tracking = True)
    source = fields.Char(string = "Source Document", tracking = True)
    prev_institute = fields.Char(string = "Prev Institute", tracking = True)
    prev_result = fields.Char(string = "Prev Result", tracking = True)
    prev_course = fields.Char(string = "Prev Course", tracking = True)
    study_goal = fields.Char(string = "Study Goal", tracking = True)
    question_1 = fields.Char(string = "Which country would you like to go?")
    question_2 = fields.Char(string = "Which program/major/subject would you prefer to study?")
    question_3 = fields.Char(string = "Write down the Referred Person Name if you have.")

    # For Personal Detail
    passport = fields.Char(string = "Student's Passport Number", tracking = True)
    nrc = fields.Char(string = "NRC No.", required = True, tracking = True)
    gender = fields.Char(string = "Gender", required = True, tracking = True)
    email = fields.Char(string = "Email", tracking = True)
    address = fields.Char(string = "Address", tracking = True)
    age = fields.Integer(string = "Age", required = True, tracking = True)
    birth = fields.Date(string = "Date Of Birth", required = True, tracking = True)
    phone = fields.Char(string = "Phone", required = True, tracking = True)
    parent_contact = fields.Char(string = "Parent's Contact", tracking = True)
    guardian = fields.Char(string = "Guardian", tracknig = True)
    income = fields.Float(string = "Family Income")

    # For Submit Button 
    def action_submit(self):
        self.state = 'submitted'

    # For Enroll Button
    def action_enroll(self):
        self.state = 'confirmed'

    # For Invoice Button
    def action_invoice(self):
        self.state = 'invoice'