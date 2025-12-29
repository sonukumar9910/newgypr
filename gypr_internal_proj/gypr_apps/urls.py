from django.urls import path,include

urlpatterns = [
    path("",include("gypr_apps.app1.urls")),
]
