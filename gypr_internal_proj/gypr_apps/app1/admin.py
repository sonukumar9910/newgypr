from django.contrib import admin
from gypr_apps.app1 import models
# Register your models here.

@admin.register(models.employees_data)
class admin_employee(admin.ModelAdmin):
    list_display=[
    "emp_id",
    "gender",
    "dob",
    "user",
    "first_name",
    "last_name",
    "mobile",
    "email",
    "address",
    "desgination",
    "joining_date",
    # "resign_date",
    # "photo",
    ]

@admin.register(models.attendence_data)
class attendence(admin.ModelAdmin):
    list_display=[
    "id",
    "employees_data",
    "date",
    "status",
    "leave_type",
    "begin_time",
    ]

@admin.register(models.leave_data)
class leave(admin.ModelAdmin):
    list_display=[
    "id",
    "user",
    "request_date",
    "start_date",
    "end_date",
    "ndays",
    "description",
    "status",
    ]

@admin.register(models.complaint_data)
class complaints(admin.ModelAdmin):
    list_display=[
    "id",
    "user",
    "date",
    "description",
    "status",
    ]

@admin.register(models.emp_all_tasks)
class empl_task(admin.ModelAdmin):
    list_display=[
    "id",
    "date",
    "assignBy",
    "assignTo",
    "deadline",
    "task_name",
    "reuirements",
    "catagory",
    "document_link",
    "solution_link",
    "credentials",
    "descriptions",
    "status",
    
    ]

@admin.register(models.expense_data)
class empl_task(admin.ModelAdmin):
    list_display=[
    "id",
    'date',
    'amount',
    'paidBy',
    'paidTo',
    'status',
    'transaction',
    ]

@admin.register(models.assets_data)
class empl_task(admin.ModelAdmin):
    list_display=[
    "id",
    'username',
    'date',
    'details',
    ]

@admin.register(models.payroll_data)
class empl_task(admin.ModelAdmin):
    list_display=[
    # "id",
    'user',
    'total_salary',
    'department',
    'emp_type',
    'bank_name',
    'bankac',
    'pfno',
    'pf_amount',
    'esi_amount',
    'basic',
    'DA',
    'HRA',
    'other',
    'medical',
    'advance'
    ]

@admin.register(models.suggesstions)
class empl_task(admin.ModelAdmin):
    list_display=[
    "id",
    'name',
    'description'
    ]

@admin.register(models.documents)
class admin_employee(admin.ModelAdmin):
    list_display=[
    "id",
    "photo",
    "aadhar",
    "Pan",
    "vid",
    "tenth",
    "twelfth",
    "ug",
    "pg",
    "certificates",
    "prev_offer_letter",
    "prev_appointment_letter",
    "prev_salary_slip",
    "prev_bank_statement",
    "prev_appraisal_letter",
    "prev_exp_letter",
    "prev_relieving_letter",
    "prev_other_doc",
    "current_joining_letter",
    ]
# admin.site.register(models.employees_data)