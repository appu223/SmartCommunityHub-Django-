from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Complaint
from .forms import ComplaintForm

@login_required(login_url='/admin/')
def complaint_list(request):
    # Filter: Show only the logged-in user's complaints
    my_complaints = Complaint.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'complaints/complaint_list.html', {'complaints': my_complaints})

@login_required(login_url='/admin/')
def complaint_create(request):
    if request.method == 'POST':
        # FILES is needed for image upload
        form = ComplaintForm(request.POST, request.FILES)
        if form.is_valid():
            complaint = form.save(commit=False)
            complaint.user = request.user
            complaint.save()
            return redirect('complaint_list')
    else:
        form = ComplaintForm()
    
    return render(request, 'complaints/complaint_form.html', {'form': form})