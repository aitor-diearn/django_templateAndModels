from django.urls import path
from . import views

urlpatterns = [
    path('', views.index),
    path('showDepartments/', views.showDepartments),
    path('showEmployees/', views.showEmployees)
]