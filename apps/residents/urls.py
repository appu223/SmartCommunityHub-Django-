from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    # Homepage
    path('', views.home, name='home'),
    
    # Authentication (Login/Logout)
    path('login/', auth_views.LoginView.as_view(template_name='residents/login.html'), name='login'),
    # Note: In Django 5+, LogoutView requires a POST request, but this works for standard setups
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    
    # Profile Page
    path('profile/', views.profile, name='profile'),
    path('register/', views.register, name='register'),
]