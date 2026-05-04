from odoo import models,fields

class ResPartnerInherit(models.Model):
    _inherit = "res.partner"

    is_student = fields.Boolean(string = "Is Student")
    student_id = fields.Char(string = "Student ID")
    name = fields.Char(required = True, tracking = True)
    nrc = fields.Char(string="NRC No.")
    gender = fields.Selection([('male', 'Male'), ('female', 'Female'), ('other', 'Other')], string="Gender")
    birth = fields.Date(string="Date of Birth")
    parent_contact = fields.Char(string="Parent's Contact")
    guardian = fields.Char(string="Guardian")
    income = fields.Float(string="Family Income")
    email = fields.Char(string = "Email")
    address = fields.Char(string = "Address")
    age = fields.Integer(string = "Age")
    phone = fields.Char(string = "Phone")
    passport = fields.Char(string = "Student's Passport Number")
    
