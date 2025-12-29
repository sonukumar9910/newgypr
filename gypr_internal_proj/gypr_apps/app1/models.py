from django.db import models
from django.contrib.auth.models import User
from datetime import datetime, timedelta
from django.utils import timezone
from django.db import models
from django.contrib.auth.models import User
from django.utils.timezone import now, timedelta

class employees_data(models.Model):
    GENDER_CHOICES = (
        ('M', 'Male'),
        ('F', 'Female'),
    )
    gender= models.CharField(max_length=1, choices=GENDER_CHOICES)
    # dob=models.CharField(max_length=10,null=False)
    dob=models.DateField(null=False)
    user=models.OneToOneField(User,on_delete=models.CASCADE)
    emp_id=models.AutoField(primary_key=True)
    first_name=models.CharField(max_length=20,null=False)
    last_name=models.CharField(max_length=20)
    mobile=models.CharField(max_length=10,null=False)
    email=models.EmailField(null=False)
    address=models.TextField(null=False)
    desgination=models.CharField(max_length=20,null=False)
    joining_date=models.DateField(null=False,default="0000-00-00")
    resign_date=models.CharField(max_length=100,null=True)
    # resign_date=models.DateField(null=True,default="0000-00-00")
    # photo=models.FileField(null=True,default="")
    is_deleted=models.BooleanField(default=False)

    def __str__(self):
        return self.first_name

class attendence_data(models.Model):
    employees_data=models.ForeignKey(employees_data,on_delete=models.PROTECT)
    date=models.DateField(auto_now_add=True)
    STATUS_CHOICES = (
        ('Present','Present'),
        ('Absent','Absent'),
        ('Leave','Leave'),
        ('Half','Half'),
        ('W/o','W/o'),
        ('Holiday','Holiday'),
        ('Pending','Pending'),
    )
    status = models.CharField(max_length=7, choices=STATUS_CHOICES)
    LEAVE_CHOICES=(
        ("EL","EL"),
        ("CL","CL"),
        ("SL","SL"),
        ("ML","ML"),
        ("PL","PL"),
        ("N","N"),
    )
    leave_type=models.CharField(max_length=2, choices=LEAVE_CHOICES,null=True)
    begin_time=models.TimeField(auto_now_add=True)

class leave_data(models.Model):
    user=models.ForeignKey(User,on_delete=models.PROTECT)
    request_date=models.DateField(auto_now_add=True)
    start_date=models.DateField()
    end_date=models.DateField()
    ndays=models.IntegerField()
    description=models.TextField(null=False)
    STATUS_CHOICES=(
        ("Accepted","Accepted"),
        ("Not Accepted","Not Accepted"),
        ("Pending","Pending")
    )
    status=models.CharField(max_length=15, choices=STATUS_CHOICES,default="Pending")
    LEAVE_CHOICES=(
        ("EL","EL"),
        ("CL","CL"),
        ("SL","SL"),
        ("ML","ML"),
        ("PL","PL"),
        ("N","N"),
    )
    leave_type=models.CharField(max_length=15, choices=LEAVE_CHOICES,default="N")
    is_deleted=models.BooleanField(default=False)
    feedback=models.TextField(null=True)


class complaint_data(models.Model):
    user=models.ForeignKey(User,on_delete=models.PROTECT)
    date=models.DateField(auto_now_add=True)
    description=models.TextField(null=False)
    STATUS_CHOICES=(
        ("Solved","Solved"),
        ("Pending","Pending"),
    )
    status=models.CharField(max_length=15, choices=STATUS_CHOICES,default="Pending")
    is_deleted=models.BooleanField(default=False)
    feedback=models.TextField(null=True)

class emp_all_tasks(models.Model):
    date=models.DateField(auto_now_add=True)
    assignBy=models.CharField(max_length=50,null=False)
    assignTo=models.CharField(max_length=50,null=False)
    deadline=models.DateField(null=True)
    task_name=models.CharField(max_length=200,null=True)
    reuirements=models.CharField(max_length=100,null=True)
    catagory_choices=(
        ("Basic","Basic"),
        ("Intermediate","Intermediate"),
        ("Advance","Advance"),
        ("Other","Other"),
    )
    catagory=models.CharField(max_length=20,choices=catagory_choices,default="Other")
    document_link=models.URLField(max_length=1000,null=True)
    solution_link=models.URLField(max_length=1000,null=True)
    credentials=models.CharField(max_length=500,null=True)
    descriptions=models.TextField(null=True)
    STATUS_CHOICES=(
        ("Assigned","Assigned"),
        ("Working","Working"),
        ("Done","Done"),
        ("Issue","Issue"),
        ("Remove","Remove"),
    )
    status=models.CharField(max_length=10, choices=STATUS_CHOICES)

class expense_data(models.Model):
    date=models.DateField(null=False)
    amount=models.IntegerField(null=False)
    paidBy=models.CharField(max_length=15)
    paidTo=models.CharField(max_length=15)
    transaction=models.TextField(max_length=200)
    STATUS_CHOICES=(
        ("Paid","Paid"),
        ("Due","Due"),
    )
    status=models.CharField(max_length=4, choices=STATUS_CHOICES)

class assets_data(models.Model):
    username=models.CharField(max_length=20,null=False)
    date=models.DateField(null=False)
    is_deleted=models.BooleanField(default=False)
    details=models.TextField()

class Announcements(models.Model):
    title=models.TextField()
    details=models.TextField()
    date=models.DateField(auto_now_add=True)
    is_deleted=models.BooleanField(default=False)

class Holidays(models.Model):
    date=models.DateField()
    name=models.CharField(max_length=200)
    other=models.TextField()
    is_deleted=models.BooleanField(default=False)


class payroll_data(models.Model):
    user=models.OneToOneField(User,on_delete=models.PROTECT,primary_key=True)
    DEPT_CHOICES=(
        ("IT","IT"),
        ("Operation","Operation"),
        ("Accounts","Accounts"),
        ("HR","HR"),
        ("Other","Other")
    )
    total_salary=models.FloatField(null=False)
    department=models.CharField(max_length=10, choices=DEPT_CHOICES)
    empt=(
        ("Intern","Intern"),
        ("FullTime","FullTime"),
        ("PartTime","PartTime"),
        ("Other","Other")
    )
    emp_type=models.CharField(max_length=10,choices=empt,null=True)
    bank_name=models.CharField(max_length=100,null=True)
    bankac=models.IntegerField(null=True)
    pfno=models.IntegerField(null=True)
    pf_amount=models.FloatField(null=True)
    esi_amount=models.FloatField(null=True)
    basic=models.FloatField(null=False)
    DA=models.FloatField(null=False)
    HRA=models.FloatField(null=False)
    other=models.FloatField(null=False)
    medical=models.FloatField(null=False)
    advance=models.FloatField(null=False)

class suggesstions(models.Model):
    name=models.CharField(max_length=30)
    description=models.TextField()

class documents(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE)
    photo=models.FileField(null=True)
    aadhar=models.FileField(null=True)
    Pan=models.FileField(null=True)
    vid=models.FileField(null=True)
    tenth=models.FileField(null=True)
    twelfth=models.FileField(null=True)
    ug=models.FileField(null=True)
    pg=models.FileField(null=True)
    certificates=models.FileField(null=True)
    prev_offer_letter=models.FileField(null=True)
    prev_appointment_letter =models.FileField(null=True)
    prev_salary_slip=models.FileField(null=True)
    prev_bank_statement=models.FileField(null=True)
    prev_appraisal_letter=models.FileField(null=True)
    prev_exp_letter=models.FileField(null=True)
    prev_relieving_letter=models.FileField(null=True)
    prev_other_doc=models.FileField(null=True)
    current_joining_letter=models.FileField(null=True)

class exe_employee_data(models.Model):
    username=models.CharField(max_length=50,null=True)
    gender = models.CharField(max_length=1)
    dob=models.DateField(null=False)
    first_name=models.CharField(max_length=20,null=False)
    last_name=models.CharField(max_length=20)
    mobile=models.CharField(max_length=10,null=False)
    email=models.EmailField(null=False)
    address=models.TextField(null=False)
    desgination=models.CharField(max_length=20,null=False)
    joining_date=models.DateField(null=False)
    resign_date=models.DateField(null=True)
    photo=models.FileField(null=True)

    def __str__(self):
        return self.first_name


# RESUME Processing section

class ConsultancyUser(models.Model):
    ROLE_CHOICES = (
        ('consultancy_user', 'Consultancy User'),
        ('admin_user', 'Admin User'),
    )

    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    username = models.CharField(max_length=50, unique=True)
    phone = models.CharField(max_length=15)
    password = models.CharField(max_length=128)  # Will store hashed password
    total_resumes = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    image = models.ImageField(upload_to='images/', null=True, blank=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='consultancy_user')

    def __str__(self):
        return f"{self.name} ({self.username})"

    class Meta:
        verbose_name = "Consultancy User"
        verbose_name_plural = "Consultancy Users"

class Resume(models.Model):
    consultancy_user = models.ForeignKey(ConsultancyUser, on_delete=models.CASCADE, related_name='resumes')
    pdf_file = models.FileField(upload_to='resumes/')
    added_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)
    resume_content = models.TextField(null=True, blank=True)
    name = models.CharField(max_length=255, default='', null=True, blank=True)
    email = models.TextField(blank=True, default='')
    phone = models.TextField(blank=True, default='')

    def __str__(self):
        return f"Resume - {self.consultancy_user.username}"

    def save(self, *args, **kwargs):
        # Update total_resumes count when a new resume is added
        if not self.pk:  # Only on creation
            self.consultancy_user.total_resumes += 1
            self.consultancy_user.save()
        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        # Update total_resumes count when a resume is deleted
        self.consultancy_user.total_resumes -= 1
        self.consultancy_user.save()
        super().delete(*args, **kwargs)

    class Meta:
        ordering = ['-updated_date']


class CustomToken(models.Model):
    user = models.ForeignKey(ConsultancyUser, on_delete=models.CASCADE, related_name='tokens')
    token = models.CharField(max_length=255, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()

    def is_valid(self):
        return now() < self.expires_at