from odoo import fields, models


class CollegeStudents(models.Model):
    _name = "college.students"
    _description = "College Students Details"

    admission_number = fields.Char(string="Admission Number", required=True)
    admission_date = fields.Date(string="Admission Date", required=True)
