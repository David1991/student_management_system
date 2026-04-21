from odoo import models, fields

class Teacher(models.Model):
    _inherit = "hr.employee"

    is_teacher = fields.Boolean(string="Is Teacher")