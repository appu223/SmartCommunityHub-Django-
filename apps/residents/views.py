from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages  # <--- FIXED IMPORT
from .forms import UserUpdateForm, ProfileUpdateForm, UserRegisterForm
from .models import Profile

# Imports for the Dashboard Stats
from events.models import Event
from complaints.models import Complaint
from classifieds.models import Classified
from helpers.models import Helper
import datetime

# ==========================
# 1. HOME VIEW (Dashboard)
# ==========================
def home(request):
    # ORM Queries to get stats
    upcoming_events = Event.objects.filter(event_date__gte=datetime.date.today()).count()
    active_complaints = Complaint.objects.exclude(status='Resolved').count()
    new_classifieds = Classified.objects.filter(is_sold=False).count()
    total_helpers = Helper.objects.count()

    context = {
        'upcoming_events': upcoming_events,
        'active_complaints': active_complaints,
        'new_classifieds': new_classifieds,
        'total_helpers': total_helpers,
    }
    return render(request, 'index.html', context)

# ==========================
# 2. PROFILE VIEW
# ==========================
@login_required
def profile(request):
    # Ensure a Profile exists for this user (prevents crash for Superuser)
    Profile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        u_form = UserUpdateForm(request.POST, instance=request.user)
        p_form = ProfileUpdateForm(request.POST, request.FILES, instance=request.user.profile)
        
        if u_form.is_valid() and p_form.is_valid():
            u_form.save()
            p_form.save()
            messages.success(request, 'Your profile has been updated!')
            return redirect('profile') # Reload page to show changes
    else:
        u_form = UserUpdateForm(instance=request.user)
        p_form = ProfileUpdateForm(instance=request.user.profile)

    context = {
        'u_form': u_form, 
        'p_form': p_form
    }
    return render(request, 'residents/profile.html', context)

# ==========================
# 3. REGISTER VIEW
# ==========================
def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            
            # CRITICAL: Create an empty Profile for the new user
            Profile.objects.create(user=user)
            
            messages.success(request, f'Account created for {username}! You can now login.')
            return redirect('login')
    else:
        form = UserRegisterForm()
        
    return render(request, 'residents/register.html', {'form': form})