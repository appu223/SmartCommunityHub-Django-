from django.urls import path
from . import views

urlpatterns = [
    path('', views.complaint_list, name='complaint_list'),
    path('raise/', views.complaint_create, name='complaint_create'),
]