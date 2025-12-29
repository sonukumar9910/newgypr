from django import template
from gypr_apps.app1 import models
from django.contrib.auth.models import User
register = template.Library()

@register.filter
def get_profile_img(username):
    try:
        url=models.employees_data.objects.get(user=username).photo.url
    except:
        user=User.objects.get(username=username)
        try:
            url=models.employees_data.objects.get(user=user).photo.url
        except:
            url=False
    if url:
        return url
    return "/static/images/profile.jpg"

@register.filter
def pending_task(username):
    return len(models.emp_all_tasks.objects.filter(assignTo=username,status="Assigned"))
@register.filter
def working_task(username):
    return len(models.emp_all_tasks.objects.filter(assignTo=username,status="Working"))
@register.filter
def done_task(username):
    return len(models.emp_all_tasks.objects.filter(assignTo=username,status="Done"))