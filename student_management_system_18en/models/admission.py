from odoo import models,fields,api
from datetime import date
from odoo.exceptions import UserError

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
    # title = fields.Selection(selection = [('doctor', 'Doctor'),
    #                                       ('madam', 'Madam'),
    #                                       ('miss', 'Miss'),
    #                                       ('mister', 'Mister'),
    #                                       ('professor', 'Professor')],
    #                                       tracking = True)
    titles = fields.Many2one('res.partner.title', string='Title', tracking=True)
    name = fields.Char(required = True, tracking = True)
    sequence = fields.Char(string = "Application Number", copy = False, readonly = True, default = "New") 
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
    student_id = fields.Char(string = "Student ID", copy = False, readonly = True, default = "New")
    # Add this field to Already Student
    already_student_id = fields.Many2one('res.partner', string="Choose Student", store = True, readonly = False, domain = [('is_student', '=', True)])
    active = fields.Boolean(default = True)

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
    gender = fields.Selection(selection = [('male', 'Male'),
                                           ('female', 'Female'),
                                           ('other', 'Other')], string = "Gender", required = True, tracking = True)
    email = fields.Char(string = "Email", tracking = True)
    address = fields.Char(string = "Address", tracking = True)
    age = fields.Integer(string = "Age", compute = "_compute_age", store = True, tracking = True)
    birth = fields.Date(string = "Date Of Birth", required = True, tracking = True)
    phone = fields.Char(string = "Phone", required = True, tracking = True)
    parent_contact = fields.Char(string = "Parent's Contact", tracking = True)
    guardian = fields.Char(string = "Guardian", tracknig = True)
    income = fields.Float(string = "Family Income")

    # For Already Student Information
    @api.onchange('already_student_id')
    def _onchange_already_student_id(self):
        if self.already_student_id:
            self.titles = self.already_student_id.title
            self.name = self.already_student_id.name
            self.student_id = self.already_student_id.student_id
            self.passport = self.already_student_id.passport
            self.nrc = self.already_student_id.nrc
            self.gender = self.already_student_id.gender
            self.email = self.already_student_id.email
            self.address = self.already_student_id.address
            self.age = self.already_student_id.age
            self.birth = self.already_student_id.birth
            self.phone = self.already_student_id.phone
            self.parent_contact = self.already_student_id.parent_contact
            self.guardian = self.already_student_id.guardian
            self.income = self.already_student_id.income

    # Calculating Age
    @api.depends('birth')
    def _compute_age(self):
        for record in self:
            if record.birth:
                today = date.today()
                birth_date = record.birth

                if birth_date > today:
                    record.age = 0
                    continue

                record.age = today.year - birth_date.year - (
                    (today.month, today.day) < (birth_date.month, birth_date.day))
            else:
                record.age = 0
    # For Birth Date Error
    @api.constrains('birth')
    def _check_birth(self):
        for record in self:
            if record.birth and record.birth >= date.today():
                raise UserError("Today and future dates are not allowed!")

    @api.model    
    def create(self, vals):    
        # For Application Number Sequence     
        if vals.get('sequence', 'New') == 'New': # New    
            vals['sequence'] = self.env['ir.sequence'].next_by_code('admission') or 'New'    
    
        # For Student ID Sequence
        if vals.get('student_id', 'New') == 'New':
            vals['student_id'] = self.env['ir.sequence'].next_by_code('admission.student') or 'New'

        return super(Admission, self).create(vals)
    
    # For Submit Button 
    def action_submit(self):
        self.state = 'submitted'

    # For Enroll Button
    def action_enroll(self):
        self.state = 'confirmed'

    # For Admission Confirm
    def action_admission_confirm(self):
        
        print ('*********')
        partner = self.env['res.partner'].search([('name', '=', self.name), ('student_id', '=', self.student_id)], limit = 1)
        if not partner:
            print("---------------------------------")
            self.env['res.partner'].create({
                'title' : self.titles.id,
                'name' : self.name,
                'student_id' : self.student_id,
                'email' : self.email,
                'phone' : self.phone,
                'address' : self.address,
                'passport' : self.passport,
                'nrc' : self.nrc,
                'gender' : self.gender,
                'age' : self.age,
                'birth' : self.birth,
                'parent_contact' : self.parent_contact, 
                'guardian' : self.guardian, 
                'income' : self.income, 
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
                    "name" : admission_id.course.name,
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
    @api.model
    def auto_convert_cron(self):
        print ("**************************************************")
        