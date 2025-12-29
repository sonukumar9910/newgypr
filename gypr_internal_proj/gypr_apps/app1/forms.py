from django import forms
from gypr_apps.app1 import models
class emp_register_form(forms.ModelForm):
    class Meta:
        model=models.employees_data
        fields=[
            'first_name',
            'last_name',
            'mobile',
            'email',
            'desgination',
            'joining_date',
            'gender',
            'dob',
            'address',
            # 'photo',
            ]
        widgets={
            'joining_date':forms.TextInput(attrs={"type":'date'}),
            'dob':forms.TextInput(attrs={"type":'date'}),
            'address':forms.Textarea(attrs={'cols': 26, 'rows': 3}),
        }
    # performing Validation
    def clean_mobile(self):
        data = self.cleaned_data.get('mobile')
        if len(data)<10:
            raise forms.ValidationError("Entered 10 digit mobile no.")
        return data

class attendence_form(forms.ModelForm):
    class Meta:
        model=models.attendence_data
        fields=[
            'status',
            'leave_type'
        ]

class leave_form(forms.ModelForm):
    class Meta:
        model=models.leave_data
        fields=[
            
            'start_date',
            'end_date',
            'description',
            'status',
            'feedback',
        ]
        widgets={
            'description':forms.Textarea(attrs={'cols': 26, 'rows': 3}),
            'start_date':forms.TextInput(attrs={"type":'date'}),
            'end_date':forms.TextInput(attrs={"type":'date'}),
            'feedback':forms.Textarea(attrs={'cols': 45, 'rows': 5}),
        }

class complent_form(forms.ModelForm):
    class Meta:
        model=models.complaint_data
        fields=[
            'description',
            'status',
            'feedback'
        ]
        widgets={
            'feedback':forms.Textarea(attrs={'cols': 45, 'rows': 5}),
            'description':forms.Textarea(attrs={'cols': 42, 'rows': 11}),
        }

class emp_task_form(forms.ModelForm):
    class Meta:
        model=models.emp_all_tasks
        fields=[
            'assignTo',
            'task_name',
            'reuirements',
            'catagory',
            'deadline',
            'credentials',
            'document_link',
            'solution_link',
            'descriptions',
            'status',
        ]
        widgets={
            'deadline':forms.TextInput(attrs={"type":'date'}),
            'descriptions':forms.Textarea(attrs={'cols': 35, 'rows': 3}),
        }
class expense_form(forms.ModelForm):
    class Meta:
        model=models.expense_data
        fields=[
            'date',
            'amount',
            'paidBy',
            'paidTo',
            'status',
            'transaction',
        ]
        widgets={
            'date':forms.TextInput(attrs={"type":'date'}),
            'transaction':forms.Textarea(attrs={'cols': 35, 'rows': 3}),
        }

class asset_form_data(forms.ModelForm):
    class Meta:
        model=models.assets_data
        fields=[
            'username',
            'date',
            'details'
        ]
        widgets={
            'date':forms.TextInput(attrs={"type":'date'}),
            'details':forms.Textarea(attrs={'cols': 35, 'rows': 3}),
        }

class paroll_form(forms.ModelForm):
    class Meta:
        model=models.payroll_data
        fields=[
            'department',
            'emp_type',
            'bank_name',
            'bankac',
            'pfno',
            'pf_amount',
            'esi_amount',
            'medical',
            'total_salary',
            'advance',
        ]
    def clean_bank_name(self):
        bank_name=self.cleaned_data.get('bank_name')
        if bank_name[0] in "0123456789":
            raise forms.ValidationError("Bank Name Can Not start From Number.")
        return bank_name
    def clean_pf_amount(self):
        data=self.cleaned_data.get('pf_amount')
        if data<0:
            raise forms.ValidationError("pf_amount Can not Be Negative.")
        return data
    def clean_pfno(self):
        data=self.cleaned_data.get('pfno')
        if data<0:
            raise forms.ValidationError("pfno Can not Be Negative.")
        return data
    def clean_bankac(self):
        data=self.cleaned_data.get('bankac')
        if data<0:
            raise forms.ValidationError("bankac Can not Be Negative.")
        return data
    def clean_esi_amount(self):
        data=self.cleaned_data.get('esi_amount')
        if data<0:
            raise forms.ValidationError("esi_amount Can not Be Negative.")
        return data
    def clean_medical(self):
        data=self.cleaned_data.get('medical')
        if data<0:
            raise forms.ValidationError("medical Can not Be Negative.")
        return data
    def clean_total_salary(self):
        data=self.cleaned_data.get('total_salary')
        if data<0:
            raise forms.ValidationError("total_salary Can not Be Negative.")
        return data
    def clean_advance(self):
        data=self.cleaned_data.get('advance')
        if data<0:
            raise forms.ValidationError("advance Can not Be Negative.")
        return data
    

class salary_generate_form(forms.Form):
    username=forms.CharField(max_length=100)
    month=forms.DateField(widget=forms.TextInput(attrs={'type': 'date'}))
    # widgets={'month':forms.TextInput(attrs={"type":'date'})}

class sugeestions_form(forms.ModelForm):
    class Meta:
        model=models.suggesstions
        fields={'name','description'}
        widgets={
            'description':forms.Textarea(attrs={'cols': 34, 'rows': 6}),
        }

class emp_pass_change_form(forms.Form):
    username=forms.CharField()
    new_password=forms.CharField(max_length=32, widget=forms.PasswordInput)
    confirm_new_password=forms.CharField(max_length=32, widget=forms.PasswordInput)

class empdata_payroll_data_form(forms.Form):
    GENDER_CHOICES = (
        ('M', 'Male'),
        ('F', 'Female'),
    )
    gender = forms.ChoiceField(choices=GENDER_CHOICES)
    dob=forms.DateField(widget=forms.TextInput(attrs={'type': 'date'}))
    first_name=forms.CharField()
    last_name=forms.CharField()
    mobile=forms.CharField()
    email=forms.EmailField()
    address=forms.CharField(widget=forms.Textarea(attrs={"rows":4, "cols":23}))
    desgination=forms.CharField()
    joining_date=forms.DateField(widget=forms.TextInput(attrs={'type': 'date'}))
    resign_date=forms.DateField(widget=forms.TextInput(attrs={'type': 'date'}))

    DEPT_CHOICES=(
        ("IT","IT"),
        ("Operation","Operation"),
        ("Accounts","Accounts"),
        ("HR","HR"),
        ("Other","Other")
    )
    total_salary=forms.FloatField()
    department=forms.ChoiceField(choices=DEPT_CHOICES)
    empt=(
        ("Intern","Intern"),
        ("FullTime","FullTime"),
        ("PartTime","PartTime"),
        ("Other","Other")
    )
    emp_type=forms.ChoiceField(choices=empt)
    bank_name=forms.CharField()
    bankac=forms.IntegerField()
    pfno=forms.IntegerField()
    pf_amount=forms.FloatField()
    esi_amount=forms.FloatField()
    medical=forms.FloatField()
    advance=forms.FloatField()

class document_forms(forms.ModelForm):
    use_required_attribute = False
    class Meta:
        model=models.documents
        fields=[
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
        widgets={
            'user':forms.TextInput(attrs={'type': 'hidden'})
        }
        
