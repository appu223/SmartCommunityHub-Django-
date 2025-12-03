from django.urls import path
from . import views

urlpatterns = [
    path('', views.helper_list, name='helper_list'),
    path('add/', views.helper_create, name='helper_create'),
]