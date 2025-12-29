from django.contrib import admin
from django.urls import path, include
from gypr_apps.app1 import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("api/v1/", include("gypr_apps.app1.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
