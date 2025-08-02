from django.conf.urls import include
from django.urls import path,include
from rest_framework.routers import DefaultRouter
from .views import EmployeeViewSet


router=DefaultRouter()
router.register(f'employee',EmployeeViewSet)



urlpatterns=[
    path("",include((router.urls)))
]