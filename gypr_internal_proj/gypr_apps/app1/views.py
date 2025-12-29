from rest_framework import viewsets
from .serializers import *
from rest_framework.decorators import action
from common.response import simple_response
from rest_framework import status
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated,IsAdminUser, AllowAny
from common.common_list_data import common_list_data
from django.shortcuts import render
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth import login,logout,authenticate
from django.http import HttpResponseRedirect,HttpResponse
from django.contrib import messages
from gypr_apps.app1 import forms,models,process
from django.contrib.auth.models import User
from django.db.models import Q
from django.contrib.auth.decorators import login_required
from django.core.exceptions import ValidationError
import calendar
from rest_framework.authentication import BaseAuthentication
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.hashers import check_password, make_password
from gypr_internal_work import settings

import datetime
from datetime import timedelta
# import xlwt

from rest_framework.parsers import MultiPartParser, FormParser, JSONParser  # Add JSONParser
from .document_content_extractor import DocumentExtractor
import tempfile
import os

from rest_framework.permissions import BasePermission
from .authentication import ConsultancyTokenAuthentication, IsConsultancyUserAuthenticated, IsConsultancyUserAdmin

from django.utils import timezone
from django.db.models import Count
from rest_framework.pagination import PageNumberPagination
from common.skills_data import find_skills_in_text, SKILLS_LIST # Add this import
from rest_framework.authtoken.models import Token  # Ensure you import Token

import secrets
from datetime import timedelta
from django.utils.timezone import now


# Custom permission class for ConsultancyUser
class IsConsultancyUser(BasePermission):
    def has_permission(self, request, view):
        # Check if user has a valid token and is a consultancy user
        if not request.auth:
            return False
        try:
            consultancy_user = ConsultancyUser.objects.get(username=request.user.username)
            request.consultancy_user = consultancy_user
            return True
        except ConsultancyUser.DoesNotExist:
            return False
            
class CustomPagination(PageNumberPagination):
    page_size = 10  # Default number of items per page
    page_size_query_param = 'page_size'  # Allow clients to set the page size
    max_page_size = 100  # Maximum page size allowed

    def get_paginated_response(self, data):
        print("Paginated Data:", data)  # Debugging line
        return {
            'next': self.get_next_link(),
            'previous': self.get_previous_link(),
            'count': self.page.paginator.count,
            'total_pages': self.page.paginator.num_pages,
            'current_page': self.page.number,
            'results': data
        }

currdate=str(datetime.datetime.now().date())

# user login
# def login_gypr(request):
#     if request.method=="POST":
#         login_form=AuthenticationForm(request,request.POST)
#         if login_form.is_valid():
#             username=login_form.cleaned_data.get('username')
#             password=login_form.cleaned_data.get('password')
#             user=authenticate(request,username=username,password=password)
#             if user:
#                 login(request,user)
#                 if request.user.is_superuser:
#                     return render(request,'app1/adminPannel.html',{'login_user':user}) #for admin
#                 # return HttpResponseRedirect("/app/emp_all_tasks/")
#                 emp_data=models.employees_data.objects.get(user=request.user)
#                 id=emp_data.emp_id
#                 return render(request,'app1/employeePannel.html',{"justLogin":True,"username":request.user,"id":id})
#         return render(request,'app1/LoginPage.html',{'form':login_form})  # displaying error.
#     else:
#         login_form=AuthenticationForm()
#         return render(request,'app1/LoginPage.html',{'form':login_form})
# # user logout
# @login_required(login_url='/app')
# def logout_gypr(request):
#     logout(request)
#     return HttpResponseRedirect('/')

# # employree creation
# @login_required(login_url='/app')
# def create_employee(request):
#     method=request.method
#     if request.user.is_superuser:
#         if method=="POST":
#             form=UserCreationForm(request.POST)
#             if form.is_valid():
#                 form.save()
#                 # messages.success(request, 'Employees Created Successful,Please Complete this Form..')
#                 register_form=forms.emp_register_form()
#                 return render(request,"app1/adminPannel.html",{'register_form':register_form,'username':form.cleaned_data.get('username')})
#             else:
#                 return render(request,"app1/adminPannel.html",{'form':form})    # display error
#         else :
#             form=UserCreationForm()
#             return render(request,"app1/adminPannel.html",{'form':form})
#     return HttpResponse("<h3>Action not allowed </h3>")

# # employee registration
# @login_required(login_url='/app')
# def emp_register(request):
#     if request.method=="POST" and request.user.is_superuser:
#         register_form=forms.emp_register_form(request.POST)
#         if register_form.is_valid():
#             emp_table=models.employees_data()
#             emp_table.first_name=register_form.cleaned_data.get('first_name')
#             emp_table.last_name=register_form.cleaned_data.get('last_name')
#             emp_table.mobile=register_form.cleaned_data.get('mobile')
#             emp_table.email=register_form.cleaned_data.get('email')
#             emp_table.address=register_form.cleaned_data.get('address')
#             emp_table.desgination=register_form.cleaned_data.get('desgination')
#             emp_table.joining_date=register_form.cleaned_data.get('joining_date')
#             emp_table.gender=register_form.cleaned_data.get('gender')
#             emp_table.dob=register_form.cleaned_data.get('dob')
#             emp_table.user=User.objects.get(username=request.POST.get('username'))
#             emp_table.save()

#             payroll_form=forms.paroll_form()

#             return render(request,"app1/adminPannel.html",{'payroll_form':payroll_form,"username":emp_table.user})
#         else:
#             return render(request,"app1/adminPannel.html",{'register_form':register_form,'username':request.POST.get('username')})
#     else:
#         return HttpResponse("<h3>Action not allowed </h3>")

# # saving payroll data
# @login_required(login_url='/app')
# def save_payroll(request):
#     if request.user.is_superuser:
#         if request.method=='POST':
#             fm=forms.paroll_form(request.POST) # only for validating data
#             if not fm.is_valid():
#                 return render(request,"app1/adminPannel.html",{'payroll_form':fm,"username":request.POST.get('username')})

#             total_salary=float(request.POST.get('total_salary'))
#             payroll_obj=models.payroll_data()
#             payroll_obj.user=User.objects.get(username=request.POST.get('username'))
#             payroll_obj.total_salary=total_salary
#             payroll_obj.department=request.POST.get('department')
#             payroll_obj.bank_name=request.POST.get('bank_name')
#             payroll_obj.bankac=request.POST.get('bankac')
#             payroll_obj.pfno=request.POST.get('pfno')
#             payroll_obj.pf_amount=request.POST.get('pf_amount')
#             payroll_obj.esi_amount=request.POST.get('esi_amount')
#             payroll_obj.basic=(total_salary*30)/100
#             payroll_obj.DA=0
#             payroll_obj.emp_type=request.POST.get('emp_type')
#             payroll_obj.HRA=(total_salary*40)/100
#             payroll_obj.medical=request.POST.get('medical')
#             payroll_obj.advance=request.POST.get('advance')
#             payroll_obj.other=round(total_salary-(float(payroll_obj.basic)+float(payroll_obj.HRA)+float(payroll_obj.medical)),2)
#             payroll_obj.save()
#             messages.success(request,"Employee Registeration Successfull , Add More Employee.")
#             return render(request,"app1/adminPannel.html",{"form":UserCreationForm()})


#     return HttpResponse("<h3>Action not allowed </h3>")
# # return all employee
# @login_required(login_url='/app')
# def get_employee(request):
#     if request.user.is_superuser:
#         if request.GET.get('emp_name'):
#             all_employees=models.employees_data.objects.filter(first_name=request.GET.get('emp_name'))
#         else:
#             all_employees=models.employees_data.objects.all()
#         return render(request,"app1/adminPannel.html",{'all_employees':all_employees})
#     return HttpResponse("<h3>Action not allowed </h3>")

# # attendnce proceess
# @login_required(login_url='/app')
# def attendence_view(request):
#     if request.user.is_superuser:
#         isPost=False
#         # attendence saving
#         currdate=str(datetime.datetime.now().date())
#         pdate=request.POST.get("currdate")
#         if pdate:
#             currdate=pdate

#         if request.method=="POST":
#             atten_table=models.attendence_data.objects.filter(employees_data=request.POST.get('user'),date=currdate)[0]
#             atten_table.status=request.POST.get('status')
#             atten_table.leave_type=request.POST.get('leave_type')
#             atten_table.save()
#             isPost=True

#         if request.method=="GET" or isPost:
#             isPost=True
#             checkAtten=models.attendence_data.objects.filter(date=currdate)
#             all_emp=models.employees_data.objects.all()
#             if len(checkAtten)==0:
#                 isPost=False
#                 for emp in all_emp:
#                     atten_table=models.attendence_data()
#                     atten_table.employees_data=emp
#                     atten_table.status="Pending"
#                     atten_table.leave_type="N"
#                     atten_table.save()

#             # combineed form object with employees_data
#             combined_data=[]
#             for emp in all_emp:
#                 attendence_obj=models.attendence_data.objects.filter(employees_data=emp,date=currdate)
#                 try:
#                     atte_bound_form=forms.attendence_form(initial={'status':attendence_obj[0].status,'leave_type':attendence_obj[0].leave_type})
#                     combined_data.append((emp,atte_bound_form))
#                 except:
#                     pass


#             return render(request,"app1/adminPannel2.html",{'combined_data':combined_data,"currdate":currdate,"isPost":isPost})

#     return HttpResponse("<h3>Action not allowed </h3>")


# # filter on attendence
# @login_required(login_url='/app')
# def find_atten(request):
#     if request.user.is_superuser:
#         onedate=request.GET.get("onedate")

#         all_emp=models.employees_data.objects.all()

#         # combineed form object with employees_data
#         combined_data=[]
#         for emp in all_emp:
#             attendence_obj=models.attendence_data.objects.filter(employees_data=emp,date=onedate)
#             try:
#                 atte_bound_form=forms.attendence_form(initial={'status':attendence_obj[0].status,'leave_type':attendence_obj[0].leave_type})
#                 combined_data.append((emp,atte_bound_form))
#             except:
#                 pass


#         return render(request,"app1/adminPannel2.html",{'combined_data':combined_data,"currdate":onedate})

#     return HttpResponse("<h3>Action not allowed </h3>")

# # Leave form viwes
# @login_required(login_url='/app')
# def leave_view(request):
#     leave_form=forms.leave_form()
#     if request.method=="POST":
#         if request.user.is_superuser:
#             leave_data_obj=models.leave_data.objects.get(id=request.POST['user_id'])
#             leave_data_obj.status=request.POST['status']
#             leave_data_obj.feedback=request.POST['feedback']
#             leave_data_obj.save()
#             return HttpResponseRedirect("/app/leave_request/")
#     else:
#         if request.user.is_superuser:
#             all_leave_requests=models.leave_data.objects.all().order_by("-id")
#             return render(request,"app1/adminPannel2.html",{"leave_all_d":all_leave_requests})
#         leave_data=models.leave_data.objects.filter(user=request.user).order_by("-id")
#         emp_data=models.employees_data.objects.get(user=request.user)
#         id=emp_data.emp_id
#         return render(request,'app1/employeePannel2.html',{'username':request.user.username,"leaveView":leave_data,'leave':True,"id":id})

# # Leave Teacking
# @login_required(login_url='/app')
# def leave_track(request,id):
#     return process.leave_details(request,id)

# @login_required(login_url='/app')
# def create_leave(request):
#     return process.create_leave(request)


# # complaints view handling
# @login_required(login_url='/app')
# def complaint_view(request):
#     # deleting complent
#     delete=request.GET.get("delete")
#     if delete:
#         models.complaint_data.objects.get(id=delete).delete()

#     if request.method=="POST":
#         if request.user.is_superuser:
#             comp_obj=models.complaint_data.objects.get(id=request.POST.get("user_id"))
#             comp_obj.status=request.POST.get("status")
#             comp_obj.feedback=request.POST.get("feedback")
#             comp_obj.save()

#             cmplanit_data=models.complaint_data.objects.filter().order_by('-id')
#             return render(request,"app1/adminPannel2.html",{"comb_comlaint":cmplanit_data})

#         else:
#             emp_data=models.employees_data.objects.get(user=request.user)
#             id=emp_data.emp_id
#             cmplanit_data=models.complaint_data()
#             cmplanit_data.user=request.user
#             cmplanit_data.description=request.POST.get('description')
#             cmplanit_data.status="Pending"

#             cmplanit_data.save()
#             messages.success(request, 'Complements Submition Successfully')

#             return render(request,'app1/employeePannel.html',{"id":id,'username':request.user.username,"cmplanit_form":forms.complent_form()})
#     else:
#         if request.user.is_superuser:
#             cmplanit_data=models.complaint_data.objects.filter().order_by('-id')
#             return render(request,"app1/adminPannel2.html",{"comb_comlaint":cmplanit_data})
#         else:
#             emp_data=models.employees_data.objects.get(user=request.user)
#             id=emp_data.emp_id
#             cmplanit_data=models.complaint_data.objects.filter(user=request.user).order_by('-id')
#             return render(request,'app1/employeePannel.html',{"id":id,'username':request.user.username,"complaintView":True,"cmplanit_data":cmplanit_data})

# @login_required(login_url='/app')
# def complaint_details(request,id):
#     comp_data=models.complaint_data.objects.get(id=id)
#     if request.user.is_superuser:
#         if request.method=="POST":
#             pass
#         else:
#             comp_form=forms.complent_form(
#                 initial={
#                     "description":comp_data.description,
#                     "status":comp_data.status,
#                     "feedback":comp_data.feedback
#                 }
#             )
#             return render(request,'app1/adminPannel2.html',{"id":id,"comp_data":comp_data,"comp_form":comp_form})
#     return render(request,'app1/employeePannel2.html',{"id":id,"view_complant":comp_data,'username':request.user.username})

# @login_required(login_url='/app')
# def create_compaint(request):
#     return process.complaint_creation(request)

# # employees task handled
# @login_required(login_url='/app')
# def task_view(request):
#     if request.method=="POST":
#         tssk_obj=models.emp_all_tasks.objects.get(id=request.POST.get('id'))
#         tssk_obj.status=request.POST.get('status')
#         tssk_obj.save()

#     all_task=models.emp_all_tasks.objects.filter(Q(assignTo=request.user)|Q(assignBy=request.user)).order_by('-id')
#     # all_task=all_task.exclude(status="Remove")
#     process.filter_download_data=all_task

#     combine_Task=[]
#     for task in all_task:
#         form=forms.emp_task_form(initial={"status":task.status})
#         combine_Task.append((task,form))
#     isTask=True if len(combine_Task)==0 else False
#     emp_data=models.employees_data.objects.get(user=request.user)
#     id=emp_data.emp_id
#     return render(request,"app1/employeePannel.html",{"combine_Task":combine_Task,"username":request.user.username,"isTask":isTask,'id':id})
# # assing task
# @login_required(login_url='/app')
# def assign_task_view(request):
#     emp_data=models.employees_data.objects.get(user=request.user)
#     id=emp_data.emp_id
#     if request.method=="POST":
#         task_id=request.POST.get("task_id")
#         task_form=forms.emp_task_form()
#         try:
#             assingto=User.objects.get(username=request.POST.get('assignTo'))
#         except:
#             assingto=None

#         if assingto==None:
#             messages.warning(request, 'Please Enter Correct Username')
#             return render(request,"app1/employeePannel.html",{"task_form":task_form,"username":request.user.username})

#         if task_id:
#             #for updating tasks
#             taskobject=models.emp_all_tasks.objects.get(id=task_id)
#         else:
#             taskobject=models.emp_all_tasks()
#         taskobject.assignBy=request.user.username
#         taskobject.assignTo=request.POST.get('assignTo')
#         taskobject.task_name=request.POST.get('task_name')
#         taskobject.reuirements=request.POST.get('reuirements')
#         taskobject.catagory=request.POST.get('catagory')
#         taskobject.status=request.POST.get('status')
#         taskobject.deadline=request.POST.get('deadline')
#         taskobject.credentials=request.POST.get('credentials')
#         taskobject.document_link=request.POST.get('document_link')
#         taskobject.solution_link=request.POST.get('solution_link')
#         taskobject.descriptions=request.POST.get('descriptions')
#         taskobject.status="Assigned"
#         taskobject.save()
#         messages.warning(request, 'Task Assigned Successfully.')
#         return render(request,"app1/employeePannel.html",{"id":id,"task_form":task_form,"username":request.user.username})

#     else:
#         task_form=forms.emp_task_form()
#         return render(request,"app1/employeePannel.html",{"id":id,"task_form":task_form,"username":request.user.username})

# @login_required(login_url='/app')
# def task_details(request):
#     task_id=request.GET.get("task_id")
#     task_obj=models.emp_all_tasks.objects.get(id=task_id)
#     assigner=task_obj.assignBy
#     curruser=request.user.username
#     if request.method=="POST":
#         pass
#     else:
#         if curruser==assigner:
#             intial={
#                 'assignTo':task_obj.assignTo,
#                 'task_name':task_obj.task_name,
#                 'reuirements':task_obj.reuirements,
#                 'catagory':task_obj.catagory,
#                 'deadline':task_obj.deadline,
#                 'credentials':task_obj.credentials,
#                 'document_link':task_obj.document_link,
#                 'solution_link':task_obj.solution_link,
#                 'descriptions':task_obj.descriptions,
#                 'status':task_obj.status,
#             }

#             taskform=forms.emp_task_form(initial=intial)
#             return render(request,"app1/employeePannel.html",{"id":task_id,"task_form":taskform,"task_id":task_id,"username":request.user.username})

#         else:
#             return render(request,"app1/employeePannel.html",{"id":task_id,"task_obj":task_obj,"username":curruser})


# # return all task done,working assigned
# @login_required(login_url='/app')
# def all_emplyees_task_view(request):
#     if request.user.is_superuser:
#         if request.GET.get("id"):
#             task_obj=models.emp_all_tasks.objects.get(id=request.GET.get("id"))
#             task_obj.delete()
#         all_emp_tasks=models.emp_all_tasks.objects.all()
#         process.filter_download_data=all_emp_tasks
#         return render(request,"app1/adminPannel2.html",{"all_emp_tasks":all_emp_tasks})
#     else:
#         task_obj=models.emp_all_tasks.objects.get(id=request.GET.get("id"))
#         task_obj.delete()
#         return HttpResponseRedirect("/app/emp_all_tasks/")


#     return HttpResponse("<h2>Action not allowed</h2>")

# # task filterations
# @login_required(login_url='/app')
# def task_filter(request):
#     deadline=request.GET.get("deadline")
#     assignto=request.GET.get("assignto")
#     assignBy=request.GET.get("assignBy")
#     status=request.GET.get("status")
#     all_task=models.emp_all_tasks.objects.all()
#     if request.user.is_superuser:
#         if deadline:
#             all_task=all_task.filter(deadline=deadline)
#         elif assignto:
#             all_task=all_task.filter(assignTo=assignto)
#         elif assignBy:
#             all_task=all_task.filter(assignBy=assignBy)
#         elif status:
#             all_task=all_task.filter(status=status)
#         else:
#             all_task=None
#         process.filter_download_data=all_task
#         return render(request,"app1/adminPannel2.html",{"all_emp_tasks":all_task})
#     else:
#         if deadline:
#             all_task=all_task.filter(Q(assignTo=request.user)|Q(assignBy=request.user)).filter(deadline=deadline)
#         elif assignto:
#             if assignto==request.user.username:
#                 all_task=all_task.filter(assignTo=request.user)
#             else:
#                 all_task=all_task.filter(assignTo=assignto,assignBy=request.user)
#         elif assignBy:
#             if assignBy==request.user.username:
#                 all_task=all_task.filter(assignBy=assignBy)
#             else:
#                 all_task=all_task.filter(assignTo=request.user,assignBy=assignBy)
#         elif status:
#             all_task=all_task.filter(Q(assignTo=request.user)|Q(assignBy=request.user)).filter(status=status)
#         else:
#             all_task=None

#         process.filter_download_data=all_task
#         combine_Task=[]
#         for task in all_task:
#             form=forms.emp_task_form(initial={"status":task.status})
#             combine_Task.append((task,form))
#         emp_data=models.employees_data.objects.get(user=request.user)
#         id=emp_data.emp_id
#         return render(request,"app1/employeePannel.html",{"id":id,"combine_Task":combine_Task,"username":request.user.username})


# # expenses
# @login_required(login_url='/app')
# def expense_view(request):
#     if request.user.is_superuser:
#         if request.method=="POST":
#             pass
#         else:
#             if request.GET.get('from') and request.GET.get('to'):
#                 all_expense=models.expense_data.objects.filter(date__range=[request.GET.get('from'),request.GET.get('to')])
#             elif request.GET.get('paidto'):
#                 all_expense=models.expense_data.objects.filter(paidTo__icontains=request.GET.get('paidto'))
#             else:
#                 all_expense=models.expense_data.objects.all()
#             total=0
#             for exp in all_expense:
#                 total+=exp.amount
#             return render(request,"app1/adminPannel2.html",{"all_expense":all_expense,'exp':True,'total':total})
#     return HttpResponse("<h2>Action not allowed</h2>")

# @login_required(login_url='/app')
# def exp_form_view(request):
#     if request.user.is_superuser:
#         if request.method=='POST':
#             exp_form=forms.expense_form(request.POST)
#             exp_form.save()
#             messages.success(request,"Expense added Successfully , Add More.")

#         exp_form=forms.expense_form()
#         return render(request,"app1/adminPannel2.html",{"exp_form":exp_form})

#     return HttpResponse("<h2>Action not allowed</h2>")

# # assets handling
# @login_required(login_url='/app')
# def all_assets(request):
#     if request.user.is_superuser:
#         if request.method=="POST":
#             pass
#         elif request.method=="GET" and request.GET.get('id'):
#             assermodel=models.assets_data()
#             assermodel.id=request.GET.get('id')
#             assermodel.delete()
#         all_assets=models.assets_data.objects.all()
#         return render(request,"app1/adminPannel2.html",{"all_assets":all_assets,"asset":True})
#     return HttpResponse("<h2>Action not allowed</h2>")

# # add assets form
# @login_required(login_url='/app')
# def add_assets_view(request):
#     if request.user.is_superuser:
#         if request.method=="POST":
#             try:
#                 username=User.objects.get(username=request.POST.get('username'))
#                 assetform=forms.asset_form_data(request.POST)
#                 assetform.save()
#                 messages.success(request,"Asset Added successfylly.Add More..")
#             except:
#                 messages.success(request,"Username not valid , Please enter correct Username.")
#         asset_form=forms.asset_form_data()
#         return render(request,"app1/adminPannel2.html",{"asset_form":asset_form})
#     return HttpResponse("<h2>Action not allowed</h2>")

# # return salry slip page
# @login_required(login_url='/app')
# def slip_page(request):
#     if request.user.is_superuser:
#         return render(request,"app1/adminPannel.html",{"slip_page":True})
#     else:
#         emp_data=models.employees_data.objects.get(user=request.user)
#         id=emp_data.emp_id
#         return render(request,"app1/employeePannel.html",{"id":id,"slip_page":True,"username":request.user.username})

# # salary slip generation
# @login_required(login_url='/app')
# def emp_ind_salry_gen(request):

#     if request.method=='POST':
#         data=request.POST
#         date=data.get('month').split('-')
#         year=date[0]
#         month=date[1]

#         try:
#             if request.user.is_superuser:
#                 user=User.objects.get(username=data.get('username'))
#             else:
#                 user=User.objects.get(username=request.user.username)

#             empl_data=models.employees_data.objects.get(user=user)
#             pay_data=models.payroll_data.objects.filter(user=user)[0]

#             leave=len(models.attendence_data.objects.filter(employees_data=empl_data,status="Leave",date__year=year,date__month=month))
#             absent=len(models.attendence_data.objects.filter(employees_data=empl_data,status="Absent",date__year=year,date__month=month))
#             tsalary=round(float(pay_data.total_salary)/12,2)
#             basic=(tsalary*30)/100
#             hra=(tsalary*40)/100
#             other=round(tsalary-(float(basic)+float(hra)+float(pay_data.medical)),2)
#             perdaysalry=round(tsalary/30,2)
#             pdf_data={
#                 'month':calendar.month_name[int(month)],
#                 'year':year,
#                 "Empno":empl_data.emp_id,
#                 'Bank_name':pay_data.bank_name,
#                 'department':pay_data.department,
#                 'name':empl_data.first_name+" "+empl_data.last_name,
#                 'bankacno':pay_data.bankac,
#                 'Paiddays':30,
#                 'leaves':leave,
#                 'Basic':round(basic,2),
#                 'da':pay_data.DA,
#                 'hra':round(hra,2),
#                 'other':round(other,2),
#                 'medical':pay_data.medical,
#                 'advance':pay_data.advance,
#                 'absent_amt':absent*perdaysalry,
#                 'absent_day':absent,
#                 'gross_earning':tsalary,
#                 'grooss_deduction':absent*perdaysalry,
#                 'netsalary':tsalary-(absent*perdaysalry),

#             }

#             # to generate pdf
#             img = settings.STATIC_URL + "/images/Logo-Final.png"
#             pdf_data['img']=img
#             pdf = process.html_to_pdf('app1/salaryslip.html',pdf_data)
#             return HttpResponse(pdf, content_type='application/pdf')


#         except:
#             messages.success(request,"Please enter Correct Username .")

#     slipform=forms.salary_generate_form()

#     if request.user.is_superuser:
#         return render(request,"app1/adminPannel.html",{"slipform":slipform,"slip_page":True})
#     else:
#         emp_data=models.employees_data.objects.get(user=request.user)
#         id=emp_data.emp_id
#         return render(request,"app1/employeePannel.html",{"id":id,"slipform":slipform,"slip_page":True,"username":request.user.username})

# # update employee data (payroll_data)
# @login_required(login_url='/app')
# def update_employee_payroll(request):
#     if request.user.is_superuser:
#         if request.method=="POST":
#             fm=forms.paroll_form(request.POST) # only for validating data
#             if not fm.is_valid():
#                 return render(request,"app1/adminPannel.html",{"update_form":fm})

#             try:
#                 total_salary=float(request.POST.get('total_salary'))
#                 user=User.objects.get(username=request.POST.get('username'))
#                 update_instance=models.payroll_data()
#                 update_instance.user=user
#                 update_instance.total_salary=request.POST.get('total_salary')
#                 update_instance.department=request.POST.get('department')
#                 update_instance.emp_type=request.POST.get('emp_type')
#                 update_instance.bank_name=request.POST.get('bank_name')
#                 update_instance.bankac=request.POST.get('bankac')
#                 update_instance.pfno=request.POST.get('pfno')
#                 update_instance.pf_amount=request.POST.get('pf_amount')
#                 update_instance.esi_amount=request.POST.get('esi_amount')
#                 update_instance.medical=request.POST.get('medical')
#                 update_instance.advance=request.POST.get('advance')
#                 update_instance.basic=(total_salary*30)/100
#                 update_instance.DA=0
#                 update_instance.HRA=(total_salary*40)/100
#                 update_instance.other=round(total_salary-(float(update_instance.basic)+float(update_instance.HRA)+float(update_instance.medical)),2)
#                 update_instance.save()
#                 messages.success(request,"Your Data Updated Successfully.")
#                 return render(request,"app1/adminPannel.html",{"update_form":forms.paroll_form()})
#             except:
#                 messages.success(request,"Entered Username is Not Correct.")
#                 update_form=forms.paroll_form(request.POST)
#                 return render(request,"app1/adminPannel.html",{"update_form":update_form})
#         update_form=forms.paroll_form()
#         return render(request,"app1/adminPannel.html",{"update_form":update_form})

#     return HttpResponse("<h2>Action not allowed</h2>")


# # suggestions
# @login_required(login_url='/app')
# def sugeest_view(request):
#     if request.method=="POST":
#         model_instance=models.suggesstions()
#         model_instance.description=request.POST.get('description')

#         if request.user.is_superuser:
#             model_instance.name="Admin"
#             model_instance.save()
#             return render(request,"app1/adminPannel.html")
#         else:
#             model_instance.name=request.user.username
#             model_instance.save()
#             return render(request,"app1/employeePannel.html",{"username":request.user.username})


#     suggest_form=forms.sugeestions_form()
#     if request.user.is_superuser:
#         return render(request,"app1/adminPannel.html",{"suggest_form":suggest_form})
#     else:
#         return render(request,"app1/employeePannel.html",{"suggest_form":suggest_form,"username":request.user.username})

# # profile data
# @login_required(login_url='/app')
# def emp_profile_data(request):
#     payroll_data=models.payroll_data.objects.get(user=request.user)
#     emp_data=models.employees_data.objects.get(user=request.user)
#     id=emp_data.emp_id
#     if request.GET.get("profile_tab"):
#         return render(request,"app1/employeePannel.html",{'profile':True,'username':request.user.username,"id":id})
#     return render(request,"app1/employeePannel.html",{'profile':True,'username':request.user.username,'payroll_data':payroll_data,'emp_data':emp_data,"id":id})

# # change_admin_password
# @login_required(login_url='/app')
# def changeAdminPassword(request):
#     if request.user.is_superuser:
#         if request.method=="POST":
#             pwform=PasswordChangeForm(user=request.user,data=request.POST)
#             if pwform.is_valid():
#                 pwform.save()
#                 update_session_auth_hash(request,pwform.user)
#                 messages.success(request,"Password Changed Successfully!")
#             else:
#                 return render(request,'app1/changePassword.html',{'pwform':pwform})

#         pwform=PasswordChangeForm(user=request.user)
#         return render(request,'app1/changePassword.html',{'pwform':pwform})
#     return HttpResponse("<h2>Action not allowed</h2>")

# # employe_password_change
# @login_required(login_url='/app')
# def emp_password_change(request):
#     if request.user.is_superuser:
#         if request.method=="POST":
#             emp_pass_form=forms.emp_pass_change_form(request.POST)
#             try:
#                 user=User.objects.get(username=request.POST.get('username'))

#                 password1=request.POST.get('new_password')
#                 password2=request.POST.get('confirm_new_password')

#                 # validation
#                 isvalid=True
#                 if password1!=password2:
#                     messages.error(request,"Passwords are Not Matched")
#                     isvalid=False
#                 elif len(password1)<8:
#                     messages.error(request,"Password Should be Atlease 8 digits.")
#                     isvalid=False
#                 elif user.is_superuser:
#                     messages.error(request,"This Form is not for Admin User.")
#                     isvalid=False

#                 if isvalid==False:
#                     return render(request,'app1/changePassword.html',{'emp_pass_form':emp_pass_form})


#                 user.set_password(password1)
#                 user.save()
#                 messages.success(request,"Password Updated Successfully")
#             except:
#                 messages.error(request,"Username Not Exist.")
#                 return render(request,'app1/changePassword.html',{'emp_pass_form':emp_pass_form})

#         emp_pass_form=forms.emp_pass_change_form()
#         return render(request,'app1/changePassword.html',{'emp_pass_form':emp_pass_form})


#     return HttpResponse("<h2>Action not allowed</h2>")

# @login_required(login_url='/app')
# def markAttendence(request):
#     currdate=str(datetime.datetime.now().date())

#     checkAtten=models.attendence_data.objects.filter(date=currdate)
#     if len(checkAtten)==0:
#         all_emp=models.employees_data.objects.all()
#         for emp in all_emp:
#             atten_table=models.attendence_data()
#             atten_table.employees_data=emp
#             atten_table.status="Pending"
#             atten_table.leave_type="N"
#             atten_table.save()


#     emp_ob=models.employees_data.objects.get(user=request.user)

#     attendata=models.attendence_data.objects.filter(date=currdate,employees_data=emp_ob)
#     if len(attendata)>0:
#         attendata[0].status="Present"
#         attendata[0].save()
#     else:
#         atten=models.attendence_data()
#         atten.employees_data=emp_ob
#         atten.status="Present"
#         atten.leave_type="N"
#         atten.save()
#     id=emp_ob.emp_id
#     messages.success(request,"Attendance marked successfully.")
#     return render(request,"app1/employeePannel.html",{'profile':True,'username':request.user.username,"id":id})


# # download attendendence sheet
# @login_required(login_url='/app')
# def downloadsheet(request):
#     if request.user.is_superuser:
#         if request.method=="POST":
#             response = HttpResponse(content_type='application/ms-excel')
#             response['Content-Disposition'] = 'attachment; filename="{0} to {1}.xls"'.format(request.POST.get('From'),request.POST.get('To'))
#             wb = xlwt.Workbook(encoding='utf-8')
#             ws = wb.add_sheet("sheet1")
#             row_num = 0
#             font_style = xlwt.XFStyle()
#             font_style.font.bold = True
#             columns = ['Date','Email','Name','Desgination','Status','Leave Type','Entry Time' ]
#             for col_num in range(len(columns)):
#                 ws.write(row_num, col_num, columns[col_num], font_style)
#             font_style = xlwt.XFStyle()

#             data=models.attendence_data.objects.filter(date__range=[request.POST.get('From'),request.POST.get('To')]).order_by('employees_data')
#             for my_row in data:
#                 emp=models.employees_data.objects.filter(user=my_row.employees_data.user)[0]
#                 row_num = row_num + 1
#                 ws.write(row_num, 0, my_row.date.strftime("%d-%m-%Y"), font_style)
#                 ws.write(row_num, 1, emp.email, font_style)
#                 ws.write(row_num, 2, emp.first_name+" "+emp.last_name, font_style)
#                 ws.write(row_num, 3, emp.desgination, font_style)
#                 ws.write(row_num, 4, my_row.status, font_style)
#                 ws.write(row_num, 5, my_row.leave_type, font_style)
#                 ws.write(row_num, 6, my_row.begin_time.strftime("%H:%M:%S"), font_style)
#             wb.save(response)
#             return response

#         return render(request,'app1/changePassword.html',{'monthlysheet':True})


#     return HttpResponse("<h2>Action not allowed</h2>")

# #download filtered task data
# @login_required(login_url='/app')
# def download_task_data(request):
#     return process.download_task(request)

# # updating employee from employee list page
# @login_required(login_url='/app')
# def emp_update_api(request):
#     if request.user.is_superuser:
#         isUpdated=False
#         if request.method=="POST":
#             id=request.POST['empid']
#             emp_data=models.employees_data.objects.get(emp_id=id)
#             pay_data=models.payroll_data.objects.get(user=emp_data.user)
#             updated_data=request.POST

#             # updating employee data
#             emp_data.gender=updated_data.get("gender")
#             emp_data.dob=updated_data.get("dob")
#             emp_data.first_name=updated_data.get("first_name")
#             emp_data.last_name=updated_data.get("last_name")
#             emp_data.mobile=updated_data.get("mobile")
#             emp_data.email=updated_data.get("email")
#             emp_data.address=updated_data.get("address")
#             emp_data.desgination=updated_data.get("desgination")
#             emp_data.joining_date=updated_data.get("joining_date")
#             emp_data.resign_date=updated_data.get("resign_date")
#             # updating payroll data
#             pay_data.total_salary=updated_data.get("total_salary")
#             pay_data.department=updated_data.get("department")
#             pay_data.emp_type=updated_data.get("emp_type")
#             pay_data.bank_name=updated_data.get("bank_name")
#             pay_data.bankac=updated_data.get("bankac")
#             pay_data.pfno=updated_data.get("pfno")
#             pay_data.pf_amount=updated_data.get("pf_amount")
#             pay_data.esi_amount=updated_data.get("esi_amount")
#             pay_data.medical=updated_data.get("medical")
#             pay_data.advance=updated_data.get("advance")
#             emp_data.save()
#             pay_data.save()
#             messages.success(request,"{0} Has Been Updated Successfully".format(updated_data.get("first_name")))
#             isUpdated=True


#         if(request.method=="GET" or isUpdated==True):
#             if(isUpdated):
#                 id=request.POST['empid']
#             else:
#                 id=request.GET['empid']
#             emp_data=models.employees_data.objects.get(emp_id=id)
#             pay_data=models.payroll_data.objects.get(user=emp_data.user)
#             intial={
#                 "gender":emp_data.gender,
#                 "dob":emp_data.dob,
#                 "first_name":emp_data.first_name,
#                 "last_name":emp_data.last_name,
#                 "mobile":emp_data.mobile,
#                 "email":emp_data.email,
#                 "address":emp_data.address,
#                 "desgination":emp_data.desgination,
#                 "joining_date":emp_data.joining_date,
#                 "resign_date":emp_data.resign_date,
#                 "total_salary":pay_data.total_salary,
#                 "department":pay_data.department,
#                 "emp_type":pay_data.emp_type,
#                 "bank_name":pay_data.bank_name,
#                 "bankac":pay_data.bankac,
#                 "pfno":pay_data.pfno,
#                 "pf_amount":pay_data.pf_amount,
#                 "esi_amount":pay_data.esi_amount,
#                 "medical":pay_data.medical,
#                 "advance":pay_data.advance,
#             }

#             empall_update_form=forms.empdata_payroll_data_form(initial=intial)
#             return render(request,'app1/updateEmp.html',{"empall_update_form":empall_update_form,'emp_id':id})

#     return HttpResponse("<h2>Action not allowed</h2>")


# # deleteing emp
# @login_required(login_url='/app')
# def delete_emp(request):
#     if request.user.is_superuser:
#         id=request.GET.get("id")
#         employeeObj=models.employees_data.objects.get(emp_id=id)
#         # copying employee data into another table
#         newtable=models.exe_employee_data()
#         process.copying_emp_data(employeeObj,newtable)

#         userObj=User.objects.get(username=employeeObj.user.username)
#         payrollObj=models.payroll_data.objects.get(user=employeeObj.user)
#         attendenceObj=models.attendence_data.objects.filter(employees_data=employeeObj)
#         complaintObj=models.complaint_data.objects.filter(user=userObj)
#         leaveObj=models.leave_data.objects.filter(user=userObj)
#         # deleting attendence data
#         for obj in attendenceObj:
#             obj.delete()
#         for obj in complaintObj:
#             obj.delete()
#         for obj in leaveObj:
#             obj.delete()
#         # deleting payroll data
#         payrollObj.delete()
#         # deleting employee data
#         employeeObj.delete()
#         # deleting user object
#         userObj.delete()
#         return HttpResponseRedirect("/app/get_employee/")

#     return HttpResponse("<h2>Action not allowed</h2>")

# # document uploading
# @login_required(login_url='/app')
# def doc_upload(request):
#     id=request.GET.get("empid")
#     if id is None:
#         id=request.POST.get("id")
#     return process.uploading_doc(request,id)

# @login_required(login_url='/app')
# def get_calander(request,id):
#     if request.user.is_superuser:
#         url='app1/adminPannelDoc.html'
#     else:
#         url='app1/employeePannel.html'
#     return process.Calander_(request,id,url)

# @login_required(login_url='/app')
# def forward_calander(request,id):
#     if request.user.is_superuser:
#         url='app1/adminPannelDoc.html'
#     else:
#         url='app1/employeePannel.html'
#     return process.Calander_(request,id,url,True,False)

# @login_required(login_url='/app')
# def backward_calander(request,id):
#     if request.user.is_superuser:
#         url='app1/adminPannelDoc.html'
#     else:
#         url='app1/employeePannel.html'
#     return process.Calander_(request,id,url,False,True)

# @login_required(login_url='/app')
# def upload_profile(request):
#     return process.uploading_profile_img(request)

# @login_required(login_url='/app')
# def get_ex_employe(request):
#     if request.user.is_superuser:
#         ex_employee=models.exe_employee_data.objects.all()
#         return render(request,'app1/updateEmp.html',{"ex_employee":ex_employee,'exemp':True})
#     return HttpResponse("<h4>Action Not Allowed</h4>")

"============================================================================================"

class AuthViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer

    @action(detail=False, methods=['post'])
    def login(self,request):
        data=request.data.copy()
        username=data.get("username",None)
        password=data.get("password",None)

        try:
            user=authenticate(username=username,password=password)
            if user:
                token=process.create_token(user)
                if user.is_superuser:
                    serializer_data=UserSerializer(user).data
                    serializer_data.pop("password")
                else:
                    profile=employees_data.objects.get(user=user)
                    if profile.is_deleted:
                        return simple_response(
                            {"msg":"Access Denied , Please connect to Admin."},
                            status.HTTP_400_BAD_REQUEST,
                            False
                        )

                    serializer_data=ProfileSerializer(profile).data

                serializer_data.update({"token":token})
                return simple_response(
                    {"data":serializer_data},
                    status.HTTP_200_OK,
                    True
                )
            else:
                return simple_response(
                    {"msg":"Invalid Credentials"},
                    status.HTTP_400_BAD_REQUEST,
                    False
                )
        except Exception as e:
            return simple_response(
                {"msg":str(e)},
                status.HTTP_400_BAD_REQUEST,
                False
            )

class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = ProfileSerializer
    authentication_classes = (TokenAuthentication,)
    permission_classes = (IsAuthenticated,)

    @action(detail=False, methods=['post'])
    def get_emp_detail(self,request):
        try:
            user=models.employees_data.objects.get(user=request.user)
            serializers=ProfileDetailSerializer(user)
            return simple_response({"data":serializers.data},status.HTTP_200_OK,True)
        except Exception as e:
            return simple_response({"msg":str(e)},status.HTTP_400_BAD_REQUEST,False)


    @action(detail=False, methods=['post'])
    def mark_attendence(self,request):
        try:
            user=request.user
            emplpoyee_obj=employees_data.objects.get(user=user)
            attendance_obj=attendence_data.objects.filter(employees_data=emplpoyee_obj,date=currdate)
            if len(attendance_obj)==0:
                attendance_obj=attendence_data(employees_data=emplpoyee_obj,status="Present")
                attendance_obj.save()
                serializer=AttendanceSerializer(attendance_obj)

            else:
                attendance_obj[0].status="Present"
                attendance_obj[0].save()
                serializer=AttendanceSerializer(attendance_obj[0])

            return simple_response({"data":serializer.data},status.HTTP_200_OK,True)

        except Exception as e:
            return simple_response({"msg":str(e)},status.HTTP_400_BAD_REQUEST,False)


    @action(detail=False, methods=['post'])
    def view_attendence(self,request):
        data=request.data.copy()
        from_date=data.get("from_date",None) #yyyy-mm-dd
        to_date=data.get("to_date",None)

        try:
            user=request.user
            emplpoyee_obj=employees_data.objects.get(user=user)
            attendence=attendence_data.objects.filter(employees_data=emplpoyee_obj,date__range=(from_date,to_date))
            serializer=AttendanceSerializer(attendence,many=True)

            return simple_response({"data":serializer.data},status.HTTP_200_OK,True)

        except Exception as e:
            return simple_response({"msg":str(e)},status.HTTP_400_BAD_REQUEST,False)


    @action(detail=False, methods=['post'])
    def leaves(self,request):
        try:
            user=request.user
            leaves_list=leave_data.objects.filter(user=user,is_deleted=False)
            serializer=LeaveSerializer(leaves_list,many=True)

            return simple_response({"data":serializer.data},status.HTTP_200_OK,True)

        except Exception as e:
            return simple_response({"msg":str(e)},status.HTTP_400_BAD_REQUEST,False)


    @action(detail=False, methods=['post'])
    def add_leave(self,request):
        data=request.data.copy()
        leave_id=data.get("id",None)
        try:
            if leave_id:
                leave_obj=leave_data.objects.get(id=leave_id)
                leave_serializer=LeaveSerializer(leave_obj,data=data,partial=True)
            else:
                user=request.user
                data["user"]=user.id
                leave_serializer=LeaveSerializer(data=data)
            if leave_serializer.is_valid():
                leave_serializer.save()
                return simple_response({"data":leave_serializer.data},status.HTTP_200_OK,True)
            else:
                return simple_response({"msg":str(leave_serializer.errors)},status.HTTP_400_BAD_REQUEST,False)

        except Exception as e:
            return simple_response({"msg":str(e)},status.HTTP_400_BAD_REQUEST,False)


    @action(detail=False, methods=['post'])
    def complaints(self,request):
        try:
            user=request.user
            comp_list=complaint_data.objects.filter(user=user,is_deleted=False)
            serializer=ComplaintSerializer(comp_list,many=True)

            return simple_response({"data":serializer.data},status.HTTP_200_OK,True)

        except Exception as e:
            return simple_response({"msg":str(e)},status.HTTP_400_BAD_REQUEST,False)

    @action(detail=False, methods=['post'])
    def add_complaint(self,request):
        data=request.data.copy()
        complaint_id=data.get("id",None)
        try:
            if complaint_id:
                comp_obj=complaint_data.objects.get(id=complaint_id)
                serializer=ComplaintSerializer(comp_obj,data=data,partial=True)
            else:
                user=request.user
                data["user"]=user.id
                serializer=ComplaintSerializer(data=data)
            if serializer.is_valid():
                serializer.save()
                return simple_response({"data":serializer.data},status.HTTP_200_OK,True)
            else:
                return simple_response({"msg":str(serializer.errors)},status.HTTP_400_BAD_REQUEST,False)

        except Exception as e:
            return simple_response({"msg":str(e)},status.HTTP_400_BAD_REQUEST,False)

    @action(detail=False,methods=['post'])
    def get_announcements(self,request):
        data=request.data.copy()
        try:
            res=common_list_data(request,data,[],AnnouncementSerializer,Announcements)
            return simple_response({"data":res},status.HTTP_200_OK,True)
        except Exception as e:
            return simple_response({"msg":str(e)},status.HTTP_400_BAD_REQUEST,False)

    @action(detail=False,methods=['post'])
    def list_holidays(self,request):
        data=request.data.copy()

        try:
            res=common_list_data(request,data,[],HolidaySerializer,Holidays)
            return simple_response({"data":res},status.HTTP_200_OK,True)

        except Exception as e:
            return simple_response({"msg":str(e)},status.HTTP_400_BAD_REQUEST,False)

class AdminViewSet(viewsets.ModelViewSet):
    queryset=User.objects.all()
    serializer_class=ProfileSerializer
    authentication_classes = (TokenAuthentication,)
    permission_classes = (IsAdminUser,)

    @action(detail=False,methods=['post'])
    def create_emp(self,request):
        data=request.data.copy()
        username=data.get("username",None)
        password1=data.get("password1",None)
        password2=data.get("password2",None)

        if password1!=password2:
            return simple_response({"msg":"password not matched"},status.HTTP_400_BAD_REQUEST,False)

        if len(User.objects.filter(username=username))>0:
            return simple_response({"msg":"username already exist !"},status.HTTP_400_BAD_REQUEST,False)

        try:
            user_obj=User.objects.create_user(username=username,password=password1)
            user_obj.save()
            serializer=UserSerializer(user_obj).data
            return simple_response({"data":serializer},status.HTTP_200_OK,True)

        except Exception as e:
            return simple_response({"msg":str(e)},status.HTTP_400_BAD_REQUEST,False)

    @action(detail=False,methods=['post'])
    def reset_password(self,request):
        data=request.data.copy()
        username=data.get("username",None)
        password1=data.get("password1",None)
        password2=data.get("password2",None)

        if password1!=password2:
            return simple_response({"msg":"password does not matched"},status.HTTP_400_BAD_REQUEST,False)

        try:
            user_obj=User.objects.get(username=username)
            user_obj.set_password(password1)
            user_obj.save()
            serializer=UserSerializer(user_obj).data
            return simple_response({"data":serializer},status.HTTP_200_OK,True)

        except Exception as e:
            return simple_response({"msg":str(e)},status.HTTP_400_BAD_REQUEST,False)

    @action(detail=False,methods=['post'])
    def register_emp(self,request):
        data=request.data.copy()
        emp_id=data.get("emp_id",None)

        try:
            if emp_id:
                queryset=employees_data.objects.get(emp_id=emp_id)
                serializer=ProfileSerializer(queryset,data=data,partial=True)

            else:
                serializer=ProfileSerializer(data=data)

            if serializer.is_valid():
                serializer.save()
                return simple_response({"data":serializer.data},status.HTTP_200_OK,True)
            else:
                return simple_response({"msg":serializer.errors},status.HTTP_400_BAD_REQUEST,False)

        except Exception as e:
            return simple_response({"msg":str(e)},status.HTTP_400_BAD_REQUEST,False)

    @action(detail=False,methods=['post'])
    def register_payroll(self,request):
        data=request.data.copy()
        payroll_id=data.get("id",None)

        try:
            if payroll_id:
                payroll_obj=payroll_data.objects.get(user=payroll_id)
                serializer=PayrollSerializer(payroll_obj,data=data,partial=True)
            else:
                serializer=PayrollSerializer(data=data)

            if serializer.is_valid():
                serializer.save()
                return simple_response({"data":serializer.data},status.HTTP_200_OK,True)
            else:
                return simple_response({"msg":serializer.errors},status.HTTP_400_BAD_REQUEST,False)

        except Exception as e:
            return simple_response({"msg":str(e)},status.HTTP_400_BAD_REQUEST,False)

    @action(detail=False,methods=['post'])
    def atten_list(self,request):
        data=request.data.copy()
        try:
            response=common_list_data(request,data,[],AttendanceProfileSerializer,attendence_data)
            return simple_response({"data":response},status.HTTP_200_OK,True)

        except Exception as e:
            return simple_response({"msg":str(e)},status.HTTP_400_BAD_REQUEST,False)

    @action(detail=False,methods=['post'])
    def update_atten(self,request):
        data=request.data.copy()
        atten_id=data.get("id",None)
        try:

            if atten_id:
                atten_obj=attendence_data.objects.get(id=atten_id)
                atten_obj.status=data.get("status")
                atten_obj.leave_type=data.get("leave_type")
                atten_obj.save()
                serializer=AttendanceSerializer(atten_obj)
                return simple_response({"data":serializer.data},status.HTTP_200_OK,True)

            return simple_response({"msg":"id is required."},status.HTTP_400_BAD_REQUEST,False)

        except Exception as e:
            return simple_response({"msg":str(e)},status.HTTP_400_BAD_REQUEST,False)

    @action(detail=False,methods=['post'])
    def leave_list(self,request):
        data=request.data.copy()
        try:
            res=common_list_data(request,data,[],LeaveDetailsSerializer,leave_data)
            return simple_response({"data":res},status.HTTP_200_OK,True)

        except Exception as e:
            return simple_response({"msg":str(e)},status.HTTP_400_BAD_REQUEST,False)

    @action(detail=False,methods=['post'])
    def update_leave(self,request):
        data=request.data.copy()
        leave_id=data.get("id",None)

        try:
            if leave_id:
                leave_obj=leave_data.objects.get(id=leave_id)
                serializer=LeaveSerializer(leave_obj,data=data,partial=True)
                if serializer.is_valid():
                    serializer.save()

                    emp_obj=employees_data.objects.get(user=leave_obj.user)
                    start_date=leave_obj.start_date
                    end_date=leave_obj.end_date
                    step = timedelta(days=1)


                    if data["status"]=="Accepted":
                        while start_date<=end_date:
                            atten_obj=attendence_data.objects.filter(employees_data=emp_obj,date=start_date).first()
                            if atten_obj:
                                atten_obj.status="Leave"
                                atten_obj.leave_type=leave_obj.leave_type
                            else:
                                atten_obj=attendence_data(
                                    employees_data=emp_obj,
                                    date=start_date,
                                    status="Leave",
                                    leave_type=leave_obj.leave_type
                                )
                                atten_obj.save()
                                atten_obj.date=start_date

                            atten_obj.save()
                            start_date+=step


                    return simple_response({"data":serializer.data},status.HTTP_200_OK,True)
                else:
                    return simple_response({"msg":serializer.errors},status.HTTP_400_BAD_REQUEST,False)

            return simple_response({"msg":"id is required"},status.HTTP_400_BAD_REQUEST,False)
        except Exception as e:
            return simple_response({"msg":str(e)},status.HTTP_400_BAD_REQUEST,False)

    @action(detail=False,methods=['post'])
    def asset_list(self,request):
        data=request.data.copy()
        try:
            res=common_list_data(request,data,[],AssetSerializer,assets_data)
            return simple_response({"data":res},status.HTTP_200_OK,True)
        except Exception as e:
            return simple_response({"msg":str(e)},status.HTTP_400_BAD_REQUEST,False)

    @action(detail=False,methods=['post'])
    def add_asset(self,request):
        data=request.data.copy()
        asset_id=data.get("id",None)

        try:
            if asset_id:
                queryset=assets_data.objects.get(id=asset_id)
                serializer=AssetSerializer(queryset,data=data,partial=True)
            else:
                serializer=AssetSerializer(data=data)

            if serializer.is_valid():
                serializer.save()
                return simple_response({"data":serializer.data},status.HTTP_200_OK,True)

            else:
                return simple_response({"msg":serializer.errors},status.HTTP_400_BAD_REQUEST,False)


        except Exception as e:
            return simple_response({"msg":str(e)},status.HTTP_400_BAD_REQUEST,False)


    @action(detail=False,methods=['post'])
    def complaint_list(self,request):
        data=request.data.copy()
        try:
            res=common_list_data(request,data,[],ComplaintDetailSerializer,complaint_data)
            return simple_response({"data":res},status.HTTP_200_OK,True)
        except Exception as e:
            return simple_response({"msg":str(e)},status.HTTP_400_BAD_REQUEST,False)

    @action(detail=False,methods=['post'])
    def update_complaint(self,request):
        data=request.data.copy()
        complaint_id=data.get("id",None)

        try:
            if complaint_id:
                queryset=complaint_data.objects.get(id=complaint_id)
                serializer=ComplaintSerializer(queryset,data=data,partial=True)
                if serializer.is_valid():
                    serializer.save()
                    return simple_response({"data":serializer.data},status.HTTP_200_OK,True)
                else:
                    return simple_response({"msg":serializer.errors},status.HTTP_400_BAD_REQUEST,False)

            else:
                return simple_response({"data":"id is required"},status.HTTP_400_BAD_REQUEST,False)


        except Exception as e:
            return simple_response({"msg":str(e)},status.HTTP_400_BAD_REQUEST,False)

    @action(detail=False,methods=['post'])
    def emp_list(self,request):
        data=request.data.copy()
        try:
            res=common_list_data(request,data,[],ProfileDetailSerializer,employees_data)
            return simple_response({"data":res},status.HTTP_200_OK,True)
        except Exception as e:
            return simple_response({"msg":str(e)},status.HTTP_400_BAD_REQUEST,False)

    @action(detail=False,methods=['post'])
    def dashboard(self,request):
        try:
            res={
                "total_employees":employees_data.objects.filter(is_deleted=False).count(),
                "total_present":attendence_data.objects.filter(date=currdate,status="Present").count(),
                "total_absent":attendence_data.objects.filter(date=currdate,status="Absent").count(),
                "total_leaves":attendence_data.objects.filter(date=currdate,status="Leave").count(),
                "total_half":attendence_data.objects.filter(date=currdate,status="Half").count(),
            }
            return simple_response({"data":res},status.HTTP_200_OK,True)
        except Exception as e:
            return simple_response({"msg":str(e)},status.HTTP_400_BAD_REQUEST,False)

    @action(detail=False,methods=['post'])
    def get_announcements(self,request):
        data=request.data.copy()
        try:
            res=common_list_data(request,data,[],AnnouncementSerializer,Announcements)
            return simple_response({"data":res},status.HTTP_200_OK,True)
        except Exception as e:
            return simple_response({"msg":str(e)},status.HTTP_400_BAD_REQUEST,False)

    @action(detail=False,methods=['post'])
    def add_announcements(self,request):
        data=request.data.copy()
        announce_id=data.get("id",None)

        try:
            if announce_id:
                record=Announcements.objects.get(id=announce_id)
                serilizer=AnnouncementSerializer(record,data=data,partial=True)

            else:
                serilizer=AnnouncementSerializer(data=data)

            if serilizer.is_valid():
                serilizer.save()
                return simple_response({"data":serilizer.data},status.HTTP_200_OK,True)

            return simple_response({"msg":serilizer.errors},status.HTTP_400_BAD_REQUEST,False)

        except Exception as e:
            return simple_response({"msg":str(e)},status.HTTP_400_BAD_REQUEST,False)

    @action(detail=False,methods=['post'])
    def list_holidays(self,request):
        data=request.data.copy()

        try:
            res=common_list_data(request,data,[],HolidaySerializer,Holidays)
            return simple_response({"data":res},status.HTTP_200_OK,True)

        except Exception as e:
            return simple_response({"msg":str(e)},status.HTTP_400_BAD_REQUEST,False)

    @action(detail=False,methods=['post'])
    def add_holidays(self,request):
        data=request.data.copy()
        holi_id=data.get("id",None)
        try:
            if holi_id:
                record=Holidays.objects.get(id=holi_id)
                serializer=HolidaySerializer(record,data=data,partial=True)
            else:
                serializer=HolidaySerializer(data=data)
            if serializer.is_valid():
                serializer.save()
                return simple_response({"data":serializer.data},status.HTTP_200_OK,True)

            return simple_response({"msg":serializer.errors},status.HTTP_400_BAD_REQUEST,False)

        except Exception as e:
            return simple_response({"msg":str(e)},status.HTTP_400_BAD_REQUEST,False)

    @action(detail=False,methods=['post'])
    def add_default_atten(self,request):
        try:
            all_emp=employees_data.objects.filter(is_deleted=False)
            for emp_record in all_emp:
                atten_obj=attendence_data.objects.filter(employees_data=emp_record,date=currdate).first()
                if atten_obj is None:
                    atten=attendence_data(employees_data=emp_record,status="Pending")
                    atten.save()
            return simple_response({"data":"ok"},status.HTTP_200_OK,True)

        except Exception as e:
            return simple_response({"msg":str(e)},status.HTTP_400_BAD_REQUEST,False)

# REsume Handling section

class ResumeViewSet(viewsets.ModelViewSet):
    authentication_classes = [ConsultancyTokenAuthentication]
    permission_classes=[IsConsultancyUserAuthenticated]
    pagination_class = CustomPagination
    queryset = Resume.objects.all()
    serializer_class = ResumeSerializer
    parser_classes = (MultiPartParser, FormParser, JSONParser)
    '''def get_permissions(self):
        if self.action == 'upload_resume':
            self.authentication_classes = [ConsultancyTokenAuthentication]
            return [IsConsultancyUser()]
        return [IsAuthenticated()]'''

    @action(detail=False, methods=['post'])
    def upload_resume(self, request):
        """Upload new resume (Consultancy users)"""
        try:
            # Get the file and name from form-data
            resume_file = request.FILES.get('resume_file')
            name = request.data.get('name')
            if not resume_file or not name:
                return simple_response(
                    {"msg": "Resume file and name are required"},
                    status.HTTP_400_BAD_REQUEST,
                    False
                )

            # Check file extension
            file_extension = os.path.splitext(resume_file.name)[1].lower()
            if file_extension not in ['.pdf', '.doc', '.docx']:
                return simple_response(
                    {"msg": "Only PDF, DOC, and DOCX files are allowed"},
                    status.HTTP_400_BAD_REQUEST,
                    False
                )

            # Create and save resume first
            resume = Resume(
                consultancy_user=request._user,
                pdf_file=resume_file
            )
            resume.save()

            # Now extract content and contact info from the saved file
            file_path = resume.pdf_file.path
            extractor = DocumentExtractor()
            
            if file_extension == '.pdf':
                content = extractor.extract_from_pdf(file_path)
            else:
                content = extractor.extract_from_word(file_path)

            contact_info = extractor.extract_contact_info(content)
            email_addresses = contact_info.get('email_addresses', [])
            email = ', '.join(email_addresses) if email_addresses else ""

            phone_numbers = contact_info.get('phone_numbers', [])
            phone = ', '.join(phone_numbers) if phone_numbers else ""

            # Update the resume with extracted contact info
            resume.resume_content = content
            resume.name = name
            resume.email = email
            resume.phone = phone
            resume.save()

            # Return success response
            serializer = self.serializer_class(resume)
            return simple_response(
                {
                    "msg": "Resume uploaded successfully",
                    "data": serializer.data
                },
                status.HTTP_201_CREATED,
                True
            )
        except Exception as e:
            return simple_response(
                {"msg": str(e)},
                status.HTTP_400_BAD_REQUEST,
                False
            )

    @action(detail=False, methods=['post'])
    def get_consultancy_resumes(self, request):
        try:
            data = request.data
            consultancy_id = data.get('consultancy_id')
            
            if not consultancy_id:
                return simple_response(
                    {"msg": "consultancy_id is required"},
                    status.HTTP_400_BAD_REQUEST,
                    False
                )

            try:
                consultancy = ConsultancyUser.objects.get(id=consultancy_id)
            except ConsultancyUser.DoesNotExist:
                return simple_response(
                    {"msg": "Consultancy user not found"},
                    status.HTTP_404_NOT_FOUND,
                    False
                )

            resumes = Resume.objects.filter(consultancy_user=consultancy).order_by('-updated_date')
            
            # Apply pagination
            paginator = self.pagination_class()
            paginated_data = paginator.paginate_queryset(resumes, request)
            serializer = self.serializer_class(paginated_data, many=True)
            pagination_response = paginator.get_paginated_response(serializer.data)

            response_data = {
                "consultancy_info": {
                    "name": consultancy.name,
                    "username": consultancy.username,
                    "email": consultancy.email,
                    "total_resumes": resumes.count()
                },
                "resumes": pagination_response
            }

            return simple_response(
                {"data": response_data},
                status.HTTP_200_OK,
                True
            )

        except Exception as e:
            return simple_response(
                {"msg": str(e)},
                status.HTTP_400_BAD_REQUEST,
                False
            )

    

    @action(detail=True, methods=['delete'])
    def delete_resume(self, request, pk=None):
        """Delete a specific resume (Admin only)"""
        try:
            resume = Resume.objects.get(id=pk)
            
            # Store resume info for response
            resume_info = {
                "id": resume.id,
                "consultancy_name": resume.consultancy_user.name,
                "consultancy_username": resume.consultancy_user.username,
                "added_date": resume.added_date
            }
            
            # Delete the resume file from storage
            if resume.pdf_file:
                if os.path.exists(resume.pdf_file.path):
                    os.remove(resume.pdf_file.path)
            
            # Delete the resume record
            resume.delete()
            
            return simple_response(
                {
                    "msg": "Resume deleted successfully",
                    # "deleted_resume": resume_info
                },
                status.HTTP_200_OK,
                True
            )
            
        except Resume.DoesNotExist:
            return simple_response(
                {"msg": "Resume not found"},
                status.HTTP_404_NOT_FOUND,
                False
            )
        except Exception as e:
            return simple_response(
                {"msg": str(e)},
                status.HTTP_400_BAD_REQUEST,
                False
            )

    @action(detail=True, methods=['get'])
    def download_resume(self, request, pk=None):
        """Allow an authenticated user to download a resume"""
        try:
            resume = Resume.objects.get(id=pk)
            file_path = resume.pdf_file.path
            
            if os.path.exists(file_path):
                with open(file_path, 'rb') as resume_file:
                    response = HttpResponse(resume_file.read(), content_type='application/octet-stream')
                    response['Content-Disposition'] = f'attachment; filename={os.path.basename(file_path)}'
                    return response
            else:
                return simple_response(
                    {"msg": "Resume file not found"},
                    status.HTTP_404_NOT_FOUND,
                    False
                )

        except Resume.DoesNotExist:
            return simple_response(
                {"msg": "Resume not found"},
                status.HTTP_404_NOT_FOUND,
                False
            )
        except Exception as e:
            return simple_response(
                {"msg": str(e)},
                status.HTTP_400_BAD_REQUEST,
                False
            )

    @action(detail=False, methods=['delete'], permission_classes=[IsConsultancyUserAdmin])
    def delete_all_resumes(self, request):
        """Delete all resume data (Admin only)"""
        try:
            Resume.objects.all().delete()
            return simple_response(
                {"msg": "All resumes data deleted successfully"},
                status.HTTP_200_OK,
                True
            )
            
        except Exception as e:
            return simple_response(
                {"msg": str(e)},
                status.HTTP_400_BAD_REQUEST,
                False
            )

def generate_token(user):
    token = secrets.token_hex(32)  # Generate a secure token
    expires_at = now() + timedelta(hours=24)  # Token validity (24 hour)

    # Save the token in the database
    custom_token = CustomToken.objects.create(user=user, token=token, expires_at=expires_at)
    return custom_token
        
class ConsultancyViewSet(viewsets.ModelViewSet):
    authentication_classes=[ConsultancyTokenAuthentication]
    permission_classes = [IsConsultancyUserAuthenticated, AllowAny]
    pagination_class = CustomPagination
    queryset = ConsultancyUser.objects.all()
    serializer_class = ConsultancyUserSerializer

    # authentication_classes = [IsAuthenticatedCustom]

    @action(detail=False, methods=['get'], permission_classes=[AllowAny])  # Allow authenticated users
    def get_all_consultancy_users(self, request):
        """Get a list of all consultancy users (Authenticated users only)"""
        try:
            # Get all consultancy users and order by ID (or any other field)
            consultancies = ConsultancyUser.objects.filter(role='consultancy_user').order_by('id')  # Ensure ordering

            # Prepare the response data
            response_data = [
                {
                    "id": consultancy.id,
                    "name": consultancy.name,
                    "email": consultancy.email,
                    "username": consultancy.username,
                    "phone": consultancy.phone,
                    "total_resumes": consultancy.total_resumes,
                    "created_at": consultancy.created_at,
                    "updated_at": consultancy.updated_at,
                    "image": consultancy.image.url if consultancy.image else None  # Handle image URL
                }
                for consultancy in consultancies
            ]

            # Return the response data without pagination
            return simple_response(
                {"data": response_data},
                status.HTTP_200_OK,
                True
            )

        except Exception as e:
            return simple_response(
                {"msg": str(e)},
                status.HTTP_400_BAD_REQUEST,
                False
            )

    @action(detail=False, methods=['post'], permission_classes=[IsConsultancyUserAdmin])
    def register(self, request):
        try:
            data = request.data.copy()
            
            # Validate required fields
            required_fields = ['name', 'email', 'username', 'phone', 'password', 'confirm_password', 'role']
            for field in required_fields:
                if not data.get(field):
                    return simple_response(
                        {"msg": f"{field} is required"},
                        status.HTTP_400_BAD_REQUEST,
                        False
                    )
            
            # Check if passwords match
            if data['password'] != data['confirm_password']:
                return simple_response(
                    {"msg": "Passwords don't match"},
                    status.HTTP_400_BAD_REQUEST,
                    False
                )

            # Check if username already exists
            if ConsultancyUser.objects.filter(username=data['username']).exists():
                return simple_response(
                    {"msg": "Username already exists"},
                    status.HTTP_400_BAD_REQUEST,
                    False
                )

            # Check if email already exists
            if ConsultancyUser.objects.filter(email=data['email']).exists():
                return simple_response(
                    {"msg": "Email already exists"},
                    status.HTTP_400_BAD_REQUEST,
                    False
                )

            # Create consultancy user
            serializer = ConsultancyUserCreateSerializer(data=data)
            if serializer.is_valid():
                consultancy_user = serializer.save()
                # Set is_staff and is_superuser based on role
                if data['role'] == 'admin_user':
                    consultancy_user.is_staff = True
                    consultancy_user.is_superuser = True
                    consultancy_user.save()
                
                response_data = ConsultancyUserSerializer(consultancy_user).data
                
                return simple_response(
                    {
                        "msg": "Consultancy user created successfully",
                        "data": response_data
                    },
                    status.HTTP_201_CREATED,
                    True
                )
            else:
                return simple_response(
                    {"msg": serializer.errors},
                    status.HTTP_400_BAD_REQUEST,
                    False
                )

        except Exception as e:
            return simple_response(
                {"msg": str(e)},
                status.HTTP_400_BAD_REQUEST,
                False
            )

    @action(detail=True, methods=['delete'], permission_classes=[IsConsultancyUserAdmin])
    def remove_consultancy(self, request, pk=None):
        try:
            consultancy = ConsultancyUser.objects.get(id=pk)
            
            # Get associated resumes count
            resumes_count = Resume.objects.filter(consultancy_user=consultancy).count()
            
            # Store consultancy details for response
            consultancy_info = {
                "name": consultancy.name,
                "username": consultancy.username,
                "total_resumes": resumes_count
            }
            
            # Delete the consultancy (this will also delete associated resumes due to CASCADE)
            consultancy.delete()
            
            return simple_response(
                {
                    "msg": "Consultancy user deleted successfully",
                    "deleted_consultancy": consultancy_info
                },
                status.HTTP_200_OK,
                True
            )
            
        except ConsultancyUser.DoesNotExist:
            return simple_response(
                {"msg": "Consultancy user not found"},
                status.HTTP_404_NOT_FOUND,
                False
            )
        except Exception as e:
            return simple_response(
                {"msg": f"Error deleting consultancy: {str(e)}"},
                status.HTTP_400_BAD_REQUEST,
                False
            )

    @action(detail=False, methods=['post'], permission_classes=[AllowAny], authentication_classes=[])
    def login_consultancy_user(self, request):
        data = request.data.copy()
        username = data.get("username", None)
        password = data.get("password", None)

        if not username or not password:
            return simple_response(
                {"msg": "Username and password are required"},
                status.HTTP_400_BAD_REQUEST,
                False
            )

        try:
            consultancy_user = ConsultancyUser.objects.get(username=username)

            if check_password(password, consultancy_user.password):
                customToken = generate_token(consultancy_user)
                consultancy_user.last_login = timezone.now()
                consultancy_user.save()

                return simple_response(
                    {
                        "data": {
                            "id": consultancy_user.id,
                            "username": consultancy_user.username,
                            "name": consultancy_user.name,
                            "phone": consultancy_user.phone,
                            "total_resumes": consultancy_user.total_resumes,
                            "created_at": consultancy_user.created_at,
                            "email": consultancy_user.email,
                            "user_type": consultancy_user.role,
                            "token": customToken.token
                        }
                    },
                    status.HTTP_200_OK,
                    True
                )
            else:
                return simple_response(
                    {"msg": "Invalid credentials"},
                    status.HTTP_400_BAD_REQUEST,
                    False
                )
        except ConsultancyUser.DoesNotExist:
            return simple_response(
                {"msg": "Invalid credentials"},
                status.HTTP_400_BAD_REQUEST,
                False
            )
        except Exception as e:
            return simple_response(
                {"msg": str(e)},
                status.HTTP_400_BAD_REQUEST,
                False
            )

    @action(detail=True, methods=['patch'], permission_classes=[IsConsultancyUserAdmin])
    def update_profile(self, request, pk=None):
        """Update consultancy user profile (name, username, phone only)"""
        try: 
            consultancy = ConsultancyUser.objects.get(id=pk)
            data = request.data

            # Check if username already exists for other users
            if 'username' in data and data['username'] != consultancy.username:
                if ConsultancyUser.objects.filter(username=data['username']).exists():
                    return simple_response(
                        {"msg": "Username already exists"},
                        status.HTTP_400_BAD_REQUEST,
                        False
                    )

            # Update only allowed fields
            if 'name' in data:
                consultancy.name = data['name']
            if 'username' in data:
                consultancy.username = data['username']
            if 'phone' in data:
                consultancy.phone = data['phone']
            if 'email' in data:
                consultancy.email = data['email']
            if 'password' in data:
                consultancy.password = make_password(data['password'])
            consultancy.save()

            # Return updated data
            response_data = ConsultancyUserSerializer(consultancy).data
            return simple_response(
                {
                    "msg": "Profile updated successfully",
                    "data": response_data
                },
                status.HTTP_200_OK,
                True
            )

        except ConsultancyUser.DoesNotExist:
            return simple_response(
                {"msg": "Consultancy user not found"},
                status.HTTP_404_NOT_FOUND,
                False
            )
        except Exception as e:
            return simple_response(
                {"msg": str(e)},
                status.HTTP_400_BAD_REQUEST,
                False
            )


    @action(detail=False, methods=['post'], permission_classes=[IsConsultancyUserAuthenticated])
    def logout(self, request):
        try:
            user = request.user
            customTokens = CustomToken.objects.filter(user=user)
            customTokens.delete()
            return simple_response(
                {"msg": "Logged out successfully"},
                status.HTTP_200_OK,
                True
            )
        except Exception as e:
            return simple_response(
                {"msg": str(e)},
                status.HTTP_400_BAD_REQUEST,
                False
            )
    
class ResumeSearchViewSet(viewsets.ViewSet):
    authentication_classes=[ConsultancyTokenAuthentication]
    permission_classes = [IsConsultancyUserAuthenticated]
    pagination_class = CustomPagination

    @action(detail=False, methods=['post'], permission_classes=[IsConsultancyUserAuthenticated])
    def search_resumes(self, request):
        try:
            data = request.data
            keywords = data.get('keywords')
            consultancy_id = data.get('consultancy_id')  # Optional for admin
            
            if not keywords:
                return simple_response(
                    {"msg": "Keywords are required for search"},
                    status.HTTP_400_BAD_REQUEST,
                    False
                )

            # Split keywords into list if it's a comma-separated string
            if isinstance(keywords, str):
                keywords = [k.strip() for k in keywords.split(',')]

            # Start with base queryset
            if hasattr(request, 'consultancy_user'):
                # Consultancy user can only search their own resumes
                queryset = Resume.objects.filter(consultancy_user=request.consultancy_user)
            else:
                # Admin can search all resumes
                queryset = Resume.objects.all()
                if consultancy_id:
                    queryset = queryset.filter(consultancy_user_id=consultancy_id)
            
            # Create Q objects for each keyword to search in resume_content
            from django.db.models import Q
            query = Q()
            for keyword in keywords:
                query |= Q(resume_content__icontains=keyword)
            
            # Apply the search filter
            matching_resumes = queryset.filter(query).order_by('-updated_date')

            # Add match highlights to results
            results = []
            for resume in matching_resumes:
                result = ResumeSerializer(resume).data
                # result['file_url'] = request.build_absolute_uri(resume.pdf_file.url)
                
                # Find matching context for each keyword
                matches = []
                content = resume.resume_content.lower()
                for keyword in keywords:
                    keyword = keyword.lower()
                    index = content.find(keyword)
                    if index != -1:
                        # Get surrounding context (50 chars before and after)
                        start = max(0, index - 50)
                        end = min(len(content), index + len(keyword) + 50)
                        context = "..." + content[start:end].strip() + "..."
                        matches.append({
                            'keyword': keyword,
                            'context': context
                        })
                
                result['matches'] = matches
                results.append(result)

            # Apply pagination
            paginator = self.pagination_class()
            paginated_resumes = paginator.paginate_queryset(matching_resumes, request)
            
            # Process results with pagination
            results = []
            for resume in paginated_resumes:
                result = ResumeSerializer(resume).data
                # result['file_url'] = resume.pdf_file.url
                
                # Find matching context for each keyword
                matches = []
                content = resume.resume_content.lower()
                for keyword in keywords:
                    keyword = keyword.lower()
                    index = content.find(keyword)
                    if index != -1:
                        # Get surrounding context (50 chars before and after)
                        start = max(0, index - 50)
                        end = min(len(content), index + len(keyword) + 50)
                        context = "..." + content[start:end].strip() + "..."
                        matches.append({
                            'keyword': keyword,
                            'context': context
                        })
                
                result['matches'] = matches
                results.append(result)
            pagination_response = paginator.get_paginated_response(results)

            return simple_response(
                {
                    "data": pagination_response,
                    "total_matches": matching_resumes.count(),
                    "keywords_searched": keywords,
                    "consultancy_filter": consultancy_id if not hasattr(request, 'consultancy_user') else None
                },
                status.HTTP_200_OK,
                True
            )

        except Exception as e:
            return simple_response(
                {"msg": str(e)},
                status.HTTP_400_BAD_REQUEST,
                False
            )

    @action(detail=False, methods=['get'], permission_classes=[IsConsultancyUserAuthenticated])
    def consultancy_list(self, request):
        """Get list of consultancies for filtering (Admin only)"""
        if not request.user.role=='admin_user':
            return simple_response(
                {"msg": "Only admin can access consultancy list"},
                status.HTTP_403_FORBIDDEN,
                False
            )

        try:
            consultancies = ConsultancyUser.objects.all()
            paginator = self.pagination_class()
            paginated_data = paginator.paginate_queryset(consultancies, request)
            serializer = ConsultancyUserSerializer(paginated_data, many=True)
            pagination_response = paginator.get_paginated_response(serializer.data)
            
            return simple_response(
                {"data": pagination_response},
                status.HTTP_200_OK,
                True
            )
        except Exception as e:
            return simple_response(
                {"msg": str(e)},
                status.HTTP_400_BAD_REQUEST,
                False
            )

class ResumeAnalyticsViewSet(viewsets.ViewSet):
    authentication_classes=[ConsultancyTokenAuthentication]
    permission_classes = [IsConsultancyUserAuthenticated]
    pagination_class = CustomPagination
    
    def _add_skills_analysis(self, resume):
        """Helper method to add skills analysis to resume data"""
        if resume.resume_content:
            skills_analysis = find_skills_in_text(resume.resume_content)
            return {
                **ResumeSerializer(resume).data,
                'skills_analysis': skills_analysis
            }
        return ResumeSerializer(resume).data

    @action(detail=False, methods=['post'])
    def consultancy_stats(self, request):
        """Get resume statistics for a specific consultancy or all consultancies"""
        try:
            data = request.data
            consultancy_id = data.get('consultancy_id')  # Optional
            start_date = data.get('start_date')  # Optional
            end_date = data.get('end_date')  # Optional
            
            # Get current month and today for stats
            current_month = timezone.now().month
            current_year = timezone.now().year
            today = timezone.now().date()

            if consultancy_id:
                # Stats for specific consultancy
                try:
                    consultancy = ConsultancyUser.objects.get(id=consultancy_id)
                    resumes = Resume.objects.filter(consultancy_user=consultancy)
                    
                    # Filter by date range if provided
                    if start_date and end_date:
                        resumes_in_range = resumes.filter(
                            added_date__date__range=[start_date, end_date]
                        )
                        range_count = resumes_in_range.count()
                    else:
                        range_count = None
                    
                    monthly_resumes = resumes.filter(
                        added_date__month=current_month,
                        added_date__year=current_year
                    ).count()

                    daily_resumes = resumes.filter(added_date__date=today).count()

                    # Apply pagination to resumes and add skills analysis
                    paginator = self.pagination_class()
                    paginated_resumes = paginator.paginate_queryset(resumes.order_by('-added_date'), request)
                    
                    # Process each resume with skills analysis
                    analyzed_resumes = []
                    all_skills = {}
                    skill_categories = {category: {} for category in SKILLS_LIST.keys()}
                    
                    for resume in paginated_resumes:
                        if resume.resume_content:
                            skills_analysis = find_skills_in_text(resume.resume_content)
                            
                            # Update overall skill counts
                            for skill in skills_analysis['skills_found']:
                                all_skills[skill] = all_skills.get(skill, 0) + 1
                            
                            # Update category-wise skill counts
                            for category, skills in skills_analysis['by_category'].items():
                                for skill in skills:
                                    skill_categories[category][skill] = skill_categories[category].get(skill, 0) + 1
                            
                            analyzed_resumes.append({
                                **ResumeSerializer(resume).data,
                                'skills_analysis': skills_analysis
                            })
                    
                    pagination_response = paginator.get_paginated_response(analyzed_resumes)

                    response_data = {
                        "consultancy": ConsultancyUserSerializer(consultancy).data,
                        "total_resumes": resumes.count(),
                        "current_month_resumes": monthly_resumes,
                        "today_resumes": daily_resumes,
                        "resumes": pagination_response,
                        "skills_statistics": {
                            "total_unique_skills": len(all_skills),
                            "top_skills": sorted(all_skills.items(), key=lambda x: x[1], reverse=True)[:10],
                            "skill_distribution": all_skills,
                            "category_wise_skills": {
                                category: {
                                    "total_skills": len(skills),
                                    "top_skills": sorted(skills.items(), key=lambda x: x[1], reverse=True)[:5],
                                    "all_skills": skills
                                }
                                for category, skills in skill_categories.items() if skills
                            }
                        }
                    }

                    if range_count is not None:
                        response_data.update({
                            "date_range": {
                                "start": start_date,
                                "end": end_date,
                                "total_resumes": range_count
                            }
                        })

                    return simple_response(
                        {"data": response_data},
                        status.HTTP_200_OK,
                        True
                    )
                except ConsultancyUser.DoesNotExist:
                    return simple_response(
                        {"msg": "Consultancy not found"},
                        status.HTTP_404_NOT_FOUND,
                        False
                    )
            else:
                # Stats for all consultancies
                consultancies = ConsultancyUser.objects.all()
                paginator = self.pagination_class()
                paginated_consultancies = paginator.paginate_queryset(consultancies, request)
                
                all_stats = []
                overall_skills = {}
                
                for consultancy in paginated_consultancies:
                    resumes = Resume.objects.filter(consultancy_user=consultancy)
                    consultancy_skills = {}
                    
                    # Filter by date range if provided
                    if start_date and end_date:
                        resumes_in_range = resumes.filter(
                            added_date__date__range=[start_date, end_date]
                        )
                        range_count = resumes_in_range.count()
                    else:
                        range_count = None

                    monthly_resumes = resumes.filter(
                        added_date__month=current_month,
                        added_date__year=current_year
                    ).count()
                    daily_resumes = resumes.filter(added_date__date=today).count()

                    # Analyze skills for all resumes of this consultancy
                    for resume in resumes:
                        if resume.resume_content:
                            skills_analysis = find_skills_in_text(resume.resume_content)
                            for skill in skills_analysis['skills_found']:
                                consultancy_skills[skill] = consultancy_skills.get(skill, 0) + 1
                                overall_skills[skill] = overall_skills.get(skill, 0) + 1

                    stat_data = {
                        "consultancy_details": ConsultancyUserSerializer(consultancy).data,
                        "total_resumes": resumes.count(),
                        "current_month_resumes": monthly_resumes,
                        "today_resumes": daily_resumes,
                        "skills_summary": {
                            "total_unique_skills": len(consultancy_skills),
                            "top_skills": sorted(consultancy_skills.items(), key=lambda x: x[1], reverse=True)[:5]
                        }
                    }

                    if range_count is not None:
                        stat_data["date_range_resumes"] = range_count

                    all_stats.append(stat_data)

                pagination_response = paginator.get_paginated_response(all_stats)
                response_data = {
                    "total_consultancies": consultancies.count(),
                    "consultancy_stats": pagination_response,
                    "overall_skills_statistics": {
                        "total_unique_skills": len(overall_skills),
                        "top_skills": sorted(overall_skills.items(), key=lambda x: x[1], reverse=True)[:10],
                        "skill_distribution": overall_skills
                    }
                }

                if start_date and end_date:
                    response_data["date_range"] = {
                        "start": start_date,
                        "end": end_date
                    }

                return simple_response(
                    {"data": response_data},
                    status.HTTP_200_OK,
                    True
                )

        except Exception as e:
            return simple_response(
                {"msg": str(e)},
                status.HTTP_400_BAD_REQUEST,
                False
            )
            
    @action(detail=False, methods=['post'])
    def date_range_stats(self, request):
        """Get resume statistics for a specific date range"""
        try:
            data = request.data.copy()
            start_date = data.get('start_date')
            end_date = data.get('end_date')
            consultancy_id = data.get('consultancy_id')  # Optional

            if not start_date or not end_date:
                return simple_response(
                    {"msg": "start_date and end_date are required"},
                    status.HTTP_400_BAD_REQUEST,
                    False
                )

            queryset = Resume.objects.filter(
                added_date__date__range=[start_date, end_date]
            )

            if consultancy_id:
                queryset = queryset.filter(consultancy_user_id=consultancy_id)

            # Get daily breakdown with pagination
            daily_breakdown = (
                queryset
                .values('added_date__date')
                .annotate(count=Count('id'))
                .order_by('added_date__date')
            )

            # Apply pagination to daily breakdown
            paginator = self.pagination_class()
            paginated_breakdown = paginator.paginate_queryset(daily_breakdown, request)
            
            # Format the paginated data
            formatted_breakdown = [
                {
                    "date": item['added_date__date'],
                    "count": item['count']
                } for item in paginated_breakdown
            ]

            # Analyze skills across all resumes in the date range
            all_skills = {}
            skill_categories = {category: {} for category in SKILLS_LIST.keys()}
            
            # Apply pagination to resumes for detailed analysis
            paginated_resumes = paginator.paginate_queryset(queryset.order_by('-added_date'), request)
            analyzed_resumes = []
            
            for resume in paginated_resumes:
                if resume.resume_content:
                    skills_analysis = find_skills_in_text(resume.resume_content)
                    
                    # Update overall skill counts
                    for skill in skills_analysis['skills_found']:
                        all_skills[skill] = all_skills.get(skill, 0) + 1
                    
                    # Update category-wise skill counts
                    for category, skills in skills_analysis['by_category'].items():
                        for skill in skills:
                            skill_categories[category][skill] = skill_categories[category].get(skill, 0) + 1
                    
                    analyzed_resumes.append({
                        **ResumeSerializer(resume).data,
                        'skills_analysis': skills_analysis
                    })

            # Get pagination response for both breakdowns and resumes
            daily_pagination_response = paginator.get_paginated_response(formatted_breakdown)
            resumes_pagination_response = paginator.get_paginated_response(analyzed_resumes)

            response_data = {
                "total_resumes": queryset.count(),
                "date_range": {
                    "start": start_date,
                    "end": end_date
                },
                "consultancy_id": consultancy_id,
                "daily_breakdown": daily_pagination_response,
                "resumes": resumes_pagination_response,
                "skills_statistics": {
                    "total_unique_skills": len(all_skills),
                    "top_skills": sorted(all_skills.items(), key=lambda x: x[1], reverse=True)[:10],
                    "skill_distribution": all_skills,
                    "category_wise_skills": {
                        category: {
                            "total_skills": len(skills),
                            "top_skills": sorted(skills.items(), key=lambda x: x[1], reverse=True)[:5],
                            "all_skills": skills
                        }
                        for category, skills in skill_categories.items() if skills
                    }
                }
            }

            # Add trend analysis
            if len(daily_breakdown) > 1:
                trend_analysis = {
                    "average_daily_resumes": queryset.count() / len(daily_breakdown),
                    "peak_day": max(daily_breakdown, key=lambda x: x['count']),
                    "lowest_day": min(daily_breakdown, key=lambda x: x['count'])
                }
                response_data["trend_analysis"] = trend_analysis

            return simple_response(
                {"data": response_data},
                status.HTTP_200_OK,
                True
            )
        except Exception as e:
            return simple_response(
                {"msg": str(e)},
                status.HTTP_400_BAD_REQUEST,
                False
            )


    @action(detail=False, methods=['get'])
    def overall_stats(self, request):
        try:
            # Get current month and today for stats
            current_month = timezone.now().month
            current_year = timezone.now().year
            today = timezone.now().date()

            # Get all resumes
            all_resumes = Resume.objects.all()

            # Calculate stats
            total_resumes = all_resumes.count()
            monthly_resumes = all_resumes.filter(
                added_date__month=current_month,
                added_date__year=current_year
            ).count()
            daily_resumes = all_resumes.filter(added_date__date=today).count()

            # Get consultancy stats
            consultancies = ConsultancyUser.objects.all()
            total_consultancies = consultancies.count()

            # Add skill statistics across all resumes
            all_skills = set()
            for resume in all_resumes:
                if resume.resume_content:
                    skills = find_skills_in_text(resume.resume_content)
                    print(skills)
                    all_skills.update(skills['skills_found'])

            response_data = {
                "total_resumes": total_resumes,
                "current_month_resumes": monthly_resumes,
                "today_resumes": daily_resumes,
                "total_consultancy_user": total_consultancies,
                "skill_statistics": {
                    "total_unique_skills": len(all_skills),
                    "unique_skills": list(all_skills)
                }
            }

            return simple_response(
                {"data": response_data},
                status.HTTP_200_OK,
                True
            )
        except Exception as e:
            return simple_response(
                {"msg": str(e)},
                status.HTTP_400_BAD_REQUEST,
                False
            )

