from odoo import models,fields

class TeacherSchedule(models.Model):
    _name = "teacher.schedule"
    _description = "Schedule of Teacher"
    _inherit = ["mail.thread", "mail.activity.mixin"]

    name = fields.Char(string = "Name")
    room = fields.Many2many('student.management.room')
    course = fields.Many2many('student.management.course')
    day = fields.Date(string = "Day")
    start_time = fields.Datetime(string = "Start Time")
    end_time = fields.Datetime(string = "End Time")