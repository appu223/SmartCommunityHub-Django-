from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Helper
from .forms import HelperForm
from django.db.models import Q # Required for advanced search

def helper_list(request):
    profession_filter = request.GET.get('profession')
    search_query = request.GET.get('q')

    # Start with all helpers
    helpers = Helper.objects.all()

    # Apply Filters if they exist
    if profession_filter:
        helpers = helpers.filter(profession=profession_filter)
    
    if search_query:
        # Search in Name OR Phone number
        helpers = helpers.filter(
            Q(name__icontains=search_query) | Q(phone__icontains=search_query)
        )

    return render(request, 'helpers/helper_list.html', {'helpers': helpers})

@login_required(login_url='/admin/')
def helper_create(request):
    if request.method == 'POST':
        form = HelperForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('helper_list')
    else:
        form = HelperForm()
    
    return render(request, 'helpers/helper_form.html', {'form': form})