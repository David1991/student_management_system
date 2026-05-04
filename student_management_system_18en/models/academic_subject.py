from odoo import models,fields

class AcademicSubject(models.Model):
    _name = "academic.subject"
    _description = "Academic Subject for Student Management System"
    _inherit = ["mail.thread", "mail.activity.mixin"]

    name = fields.Char(string = "Course Subject Name", required = True, tracking = True)
    type = fields.Selection(selection=[('theory', "Theory"),
                                        ('practical','Practical'),
                                        ('both','Both'),('other','Other')],string = "Type", required = True, tracking = True)
    subject_type = fields.Selection(selection=[('compulsory','Compulsory'),
                                                    ('elective','Elective')],string = "Subject Type", required = True, tracking = True)
    code = fields.Char(string = "Code", required = True, tracking = True)
    grade = fields.Float(string = "Grade Weightage", required = True, tracking = True)
    products = fields.Many2one("product.product", string = "Products", required = True, tracking = True)
    sub_price = fields.Float(related = "products.lst_price", string = "Subject Price")
    active = fields.Boolean(default = True)
