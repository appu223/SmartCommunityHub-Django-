from django.urls import path
from . import views

urlpatterns = [
    path('', views.classified_list, name='classified_list'),
    path('post/', views.classified_create, name='classified_create'),
    path('sold/<int:pk>/', views.mark_sold, name='mark_sold'),
]