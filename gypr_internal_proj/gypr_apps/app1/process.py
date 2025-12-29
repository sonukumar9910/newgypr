from rest_framework.authtoken.models import Token

# from io import BytesIO
# from django.http import HttpResponse,HttpResponseRedirect
# from django.template.loader import get_template
# from xhtml2pdf import pisa  
# from django.shortcuts import render
# from django.template.loader import render_to_string
# from gypr_internal_work import settings
# from gypr_apps.app1 import models,forms
# from django.contrib import messages
# from django.conf import settings
# from django.core.mail import send_mail

# from calendar import monthrange
# import calendar
# import datetime
# import xlwt,os
# from sendgrid import SendGridAPIClient
# from sendgrid.helpers.mail import Mail
# from dotenv import load_dotenv

filter_download_data=None
# defining the function to convert an HTML file to a PDF file
def html_to_pdf(template_src, context_dict={}):
     template = get_template(template_src)
     html  = template.render(context_dict)
     result = BytesIO()
     pdf = pisa.pisaDocument(BytesIO(html.encode("ISO-8859-1")), result)
     if not pdf.err:
         return HttpResponse(result.getvalue(), content_type='application/pdf')
     return None

def pdf(data):
    img = settings.STATIC_URL + "/images/Logo-Final.png"
    pdf = html_to_pdf('app1/salaryslip.html',data)
    # rendering the template
    return HttpResponse(pdf, content_type='application/pdf')

def download_task(request):

    response = HttpResponse(content_type='application/ms-excel')
    response['Content-Disposition'] = 'attachment; filename="task.xls"'
    wb = xlwt.Workbook(encoding='utf-8')
    ws = wb.add_sheet("sheet1")
    row_num = 0
    font_style = xlwt.XFStyle()
    font_style.font.bold = True
    columns = ['Assigned Date','AssignBy','AssignTo','Deadline','Task name',"Status",'Requirements','Category',"Document link","Solution link","Credentials","Descriptions"]
    for col_num in range(len(columns)):
        ws.write(row_num, col_num, columns[col_num], font_style)
    font_style = xlwt.XFStyle()

    data=filter_download_data
    for my_row in data:
        row_num = row_num + 1
        ws.write(row_num, 0, my_row.date.strftime("%d-%m-%Y"), font_style)
        ws.write(row_num, 1, my_row.assignBy, font_style)
        ws.write(row_num, 2, my_row.assignTo, font_style)
        ws.write(row_num, 3, my_row.deadline.strftime("%d-%m-%Y"), font_style)
        ws.write(row_num, 4, my_row.task_name, font_style)
        ws.write(row_num, 5, my_row.status, font_style)
        ws.write(row_num, 6, my_row.reuirements, font_style)
        ws.write(row_num, 7, my_row.catagory, font_style)
        ws.write(row_num, 8, my_row.document_link, font_style)
        ws.write(row_num, 9, my_row.solution_link, font_style)
        ws.write(row_num, 10, my_row.credentials, font_style)
        ws.write(row_num, 11, my_row.descriptions, font_style)
    wb.save(response)
    return response    

def complaint_creation(request):
    emp_data=models.employees_data.objects.get(user=request.user)
    id=emp_data.emp_id
    if request.method=="POST":
        new_complaint=models.complaint_data()
        new_complaint.user=request.user
        new_complaint.description=request.POST.get("description")
        new_complaint.status="Pending"
        new_complaint.feedback=""
        new_complaint.save()
        return HttpResponseRedirect("/app/complaint_box/")
    else:
        complaint_form=forms.complent_form()
        return render(request,'app1/employeePannel2.html',{"id":id,'username':request.user.username,"complaint_form":complaint_form})

def leave_details(request,id):
    leave_data=models.leave_data.objects.get(id=id)
    if request.user.is_superuser:
        leave_data_form=forms.leave_form(initial={'feedback':leave_data.feedback,"status":leave_data.status})
        return render(request,'app1/updateEmp.html',{"id":id,"leave_data":leave_data,"leave_data_form":leave_data_form})
    else:
        return render(request,'app1/employeePannel2.html',{"id":id,'username':request.user.username,"leave_data":leave_data})

def create_leave(request):
    
    delete=request.GET.get("delete")
    if delete:
        leave=models.leave_data.objects.get(id=delete)
        leave.delete()
        return HttpResponseRedirect("/app/leave_request/")

    Lform=forms.leave_form()
    if request.method=="POST":
        forn_model_obj=models.leave_data()
        forn_model_obj.user=request.user
        forn_model_obj.start_date=request.POST.get('start_date')
        forn_model_obj.end_date=request.POST.get('end_date')
        forn_model_obj.description=request.POST.get('description')
        forn_model_obj.status="Pending"
        forn_model_obj.feedback=""
        start_d_obj=datetime.datetime.strptime(request.POST.get('start_date'), '%Y-%m-%d').date()
        end_d_obj=datetime.datetime.strptime(request.POST.get('end_date'), '%Y-%m-%d').date()
        forn_model_obj.ndays=(end_d_obj-start_d_obj).days+1
        forn_model_obj.save()
        # sending email
        send_email(request,request.POST.get('rep_man'),forn_model_obj)

        return HttpResponseRedirect("/app/leave_request/")
    else:
        emp_data=models.employees_data.objects.get(user=request.user)
        id=emp_data.emp_id
        return render(request,'app1/employeePannel.html',{"id":id,'username':request.user.username,"leave_form":Lform})

def uploading_doc(request,id):
    emp=models.employees_data.objects.get(emp_id=id).user
    docobj=models.documents.objects.filter(user=emp)
    if request.user.is_superuser:
        if request.method=="POST":
            files=models.documents()
            files.user=emp
            if len(docobj)!=0:
                return update_documents(request,docobj)

            # creating new documents    
            files.photo=request.FILES.get("photo")
            files.aadhar=request.FILES.get("aadhar")
            files.Pan=request.FILES.get("Pan")
            files.vid=request.FILES.get("vid")
            files.tenth=request.FILES.get("tenth")
            files.twelfth=request.FILES.get("twelfth")
            files.ug=request.FILES.get("ug")
            files.pg=request.FILES.get("pg")
            files.certificates=request.FILES.get("certificates")
            files.prev_offer_letter=request.FILES.get("prev_offer_letter")
            files.prev_appointment_letter=request.FILES.get("prev_appointment_letter")
            files.prev_salary_slip=request.FILES.get("prev_salary_slip")
            files.prev_bank_statement=request.FILES.get("prev_bank_statement")
            files.prev_appraisal_letter=request.FILES.get("prev_appraisal_letter")
            files.prev_exp_letter=request.FILES.get("prev_exp_letter")
            files.prev_relieving_letter=request.FILES.get("prev_relieving_letter")
            files.prev_other_doc=request.FILES.get("prev_other_doc")
            files.current_joining_letter=request.FILES.get("current_joining_letter")
            files.save()
            messages.success(request,"File Uploaded Successfully")
            return HttpResponseRedirect("/app/get_employee/")
        if len(docobj)==0:
            docform=forms.document_forms()
        else:
            docform=forms.document_forms(instance=docobj[0])
        return render(request ,'app1/adminPannelDoc.html',{"docform":docform,"id":id,"user":emp})
    return HttpResponse("<h1>Action Not Allowed</h1>")

# Updating Documents 
def update_documents(request,docobj):
    files=docobj[0]
    files.photo=update_res(request,docobj[0].photo,"photo")
    files.aadhar=update_res(request,docobj[0].aadhar,"aadhar")
    files.Pan=update_res(request,docobj[0].Pan,"Pan")
    files.vid=update_res(request,docobj[0].vid,"vid")
    files.tenth=update_res(request,docobj[0].tenth,"tenth")
    files.twelfth=update_res(request,docobj[0].twelfth,"twelfth")
    files.ug=update_res(request,docobj[0].ug,"ug")
    files.pg=update_res(request,docobj[0].pg,"pg")
    files.certificates=update_res(request,docobj[0].certificates,"certificates")
    files.prev_offer_letter=update_res(request,docobj[0].prev_offer_letter,"prev_offer_letter")
    files.prev_appointment_letter=update_res(request,docobj[0].prev_appointment_letter,"prev_appointment_letter")
    files.prev_salary_slip=update_res(request,docobj[0].prev_salary_slip,"prev_salary_slip")
    files.prev_bank_statement=update_res(request,docobj[0].prev_bank_statement,"prev_bank_statement")
    files.prev_appraisal_letter=update_res(request,docobj[0].prev_appraisal_letter,"prev_appraisal_letter")
    files.prev_exp_letter=update_res(request,docobj[0].prev_exp_letter,"prev_exp_letter")
    files.prev_relieving_letter=update_res(request,docobj[0].prev_relieving_letter,"prev_relieving_letter")
    files.prev_other_doc=update_res(request,docobj[0].prev_other_doc,"prev_other_doc")
    files.current_joining_letter=update_res(request,docobj[0].current_joining_letter,"current_joining_letter")
    files.save()
    messages.success(request,"Document Updated Successfully")
    return HttpResponseRedirect("/app/get_employee/")


def update_res(client,current,doc):
    clf=client.FILES.get(doc)
    if clf is not None and current is not None:
        # deleting existing img on update docs
        current.delete() 
        return clf
    if clf is not None:
        return clf
    else:
        return current

def is_day_exist(days_tuple,day):
    for tday,color in days_tuple:
        if day==tday:
            return (tday,color)
    return False

def Calander_(request,id,url,forward=False,backward=False):
    atte_color={"Present":"green","Absent":"red","Leave":"orange","Half":"grey","Pending":"white","W/o":"blue","Holiday":"blue"}
    currdate=datetime.datetime.now()
    month=currdate.month
    year=currdate.year

    if request.session.get('cal_month') and request.session.get('cal_year'):
        if forward:
            if request.session['cal_month']<month:
                month=request.session['cal_month']+1
        if backward:
            if request.session['cal_month']>1:
                month=request.session['cal_month']-1
    
    request.session['cal_month']=month
    request.session['cal_year']=year

    emp=models.employees_data.objects.get(emp_id=id)
    all_att=models.attendence_data.objects.filter(employees_data=emp,date__year=year,date__month=month)
    atten_op=[]
    
    for record in all_att:
        data=(record.date.day,atte_color.get(record.status))
        atten_op.append(data)


    total_days=monthrange(year,month)[1]
    final_att=[]
    for day in range(1,total_days+1):
        res=is_day_exist(atten_op,day)
        if res:
            final_att.append(res)
        else:
            final_att.append((day,"white"))
    
    weakday=datetime.datetime.strptime(f"01 {month} {year}", '%d %m %Y').weekday()
    sapces=[]
    for space in range(0,(weakday+1)%7):
        sapces.append(("","white"))
    final_att=sapces+final_att

    return render(request ,url,{"emp":emp,"atten_op":final_att,"year":year,"month":calendar.month_name[month],"id":id,'username':emp.user})

def uploading_profile_img(request):
    emp=models.employees_data.objects.get(user=request.user)
    if request.method=="POST":
        if bool(emp.photo) and request.FILES.get('profile_img'):
            emp.photo.delete()
            emp.photo=request.FILES.get('profile_img')
            emp.save()
        elif(bool(emp.photo)==False and request.FILES.get('profile_img')):
            emp.photo=request.FILES.get('profile_img')
            emp.save()
    return render(request,"app1/employeePannel.html",{"profile":True,"profileImg":True,'username':request.user,"id":emp.emp_id,"profileLink":emp.photo})

def copying_emp_data(currtable,newtable):
    newtable.username=currtable.user.username
    newtable.gender=currtable.gender
    newtable.dob=currtable.dob
    newtable.first_name=currtable.first_name
    newtable.last_name=currtable.last_name
    newtable.mobile=currtable.mobile
    newtable.email=currtable.email
    newtable.address=currtable.address
    newtable.desgination=currtable.desgination
    newtable.joining_date=currtable.joining_date
    newtable.resign_date=currtable.resign_date
    newtable.photo=currtable.photo
    newtable.save()

def send_email(request,emailto,forn_model_obj):
    load_dotenv()
    message = Mail(
        from_email='portal.email@gypr.in',
        to_emails=['hr@gypr.in',emailto],
        subject=f"Request For Leave By {request.user.username} From {forn_model_obj.start_date} To {forn_model_obj.end_date}.",
        html_content=f'<div>{forn_model_obj.description}</div>')
    try:
        sg = SendGridAPIClient(os.getenv("email_api_key"))
        response = sg.send(message)
    except Exception as e:
        print("error")

def create_token(user):
    token,created=Token.objects.get_or_create(user=user)
    print(token)
    return token.key