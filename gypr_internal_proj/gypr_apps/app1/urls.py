from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()

# Register your viewsets
router.register(r'auth', views.AuthViewSet, basename='auth')
router.register(r'admin', views.AdminViewSet)
# router.register(r'',views.EmployeeViewSet)
router.register(r'', views.EmployeeViewSet, basename='employee')
router.register('resumes', views.ResumeViewSet, basename='resumes')
router.register('consultancy', views.ConsultancyViewSet, basename='consultancy')
router.register('resume-search', views.ResumeSearchViewSet, basename='resume-search')
router.register('resume-analytics', views.ResumeAnalyticsViewSet, basename='resume-analytics')

urlpatterns = router.urls

# Print all URLs for debugging
# print("\nAPI URLs:")
# for url in router.urls:
#     print(f"URL Pattern: {url.pattern}")

