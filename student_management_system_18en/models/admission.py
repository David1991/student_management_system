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
    fees = fields.Float(related = "admission_register.total_fees", tracking = True)
    application_date = fields.Datetime(string = "Application Date", required = True, tracking = True)
    admission_date = fields.Date(string = "Admission Date", required = True, tracking = True)
    class_type = fields.Selection(selection = [('online_class', "Online Class"),
                                               ('campus', 'Campus')],
                                               tracking = True)
    fees_term = fields.Selection(related = "admission_register.package_plan", tracking = True)
    course_teacher = fields.Many2one("hr.employee", tracking = True)
    discount = fields.Float(related = "admission_register.discount", string = "Discount(%)")
    already_student = fields.Boolean(string = "Already Student")
    student_id = fields.Char(string = "Student ID", required = True, tracking = True)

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

    def action_admission_confirm(self):
        
        print ('*********')
        partner = self.env['res.partner'].search([('name', '=', self.name), ('student_id', '=', 'self.student_id')], limit = 1)
        if not partner:
            print("---------------------------------")
            self.env['res.partner'].create({
                'name' : self.name,
                'student_id' : self.student_id,
                'email' : self.email,
                'phone' : self.phone,
                'is_student' : True,
            })
        
        self.state = 'admission_confirm'

    # For Invoice Button
    def action_invoice(self):
        partner = self.env['res.partner'].search([('name', '=', self.name),
        ('student_id', '=', self.student_id)], limit=1)

        print ("partner is", partner.id, partner.name, partner.student_id)
        

        admission_id  =self.env['admission.register'].search([('name', '=', self.admission_register.name)])
        if admission_id:
            print (admission_id.id, admission_id.name, admission_id.course.name, admission_id.course.id)
            invoice_line_vals = []
            invoice_line_vals.append((
                0,
                0,
                {   
                    # "product_id" : admission_id.product_id.id,
                    "product_id" : admission_id.course.id,
                    # "price_unit" : admission_id.product_id.lst_price,
                    "price_unit" : admission_id.total_fees,
                    "quantity" : 1,
                }
            ))
        else:
            print ("Not found")

        invoice = self.env["account.move"].create({
            'partner_id' : partner.id,
            'move_type' : 'out_invoice',
            'student_id' : partner.student_id,
            'invoice_line_ids' : invoice_line_vals,

        })
        if invoice:
            print ("Invoice creation is success.")   
        else :
            print ("Invoice creation is not success.") 
        # self.state = 'invoice'
        # return invoice