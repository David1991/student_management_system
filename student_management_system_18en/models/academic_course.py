from odoo import models,fields,api
from odoo.exceptions import UserError

class AcademicCourse(models.Model):
    _name = "academic.course"
    _description = "Academic Course for Student Mangement System"
    _inherit = ["mail.thread", "mail.activity.mixin"]

    name = fields.Char(string = "Course Name", required = True, tracking = True)
    code = fields.Char(string = "Course Code", required = True, tracking = True)
    minimun_unit = fields.Float(string = "Minimun Unit Load", required = True, tracking = True)
    maximun_unit = fields.Float(string = "Maximun Unit Load", required = True, tracking = True)
    parent_course = fields.Many2one("academic.course", string = "Parent Course", tracking = True)
    subject_id = fields.Many2many("academic.subject")
    total_fee = fields.Float(string="Total Fee", compute="_compute_total_fee",
    store=True)
    active = fields.Boolean(default = True)

    @api.constrains('minimun_unit', 'maximun_unit') 
    def _check_constrains(self):
        for record in self:
            if record.minimun_unit > record.maximun_unit:
                raise UserError("The Maximun Unit Load cannot be greater than the Minimun Unit Load.")
            
    @api.depends('subject_id', 'subject_id.products', 'subject_id.sub_price')
    def _compute_total_fee(self):
        for rec in self:
            total = 0.0
            for subject in rec.subject_id:
                if subject.products:
                    total += subject.sub_price
            rec.total_fee = total