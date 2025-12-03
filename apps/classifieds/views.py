from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Classified
from .forms import ClassifiedForm

def classified_list(request):
    # Get category from URL (e.g., ?category=Furniture)
    category_filter = request.GET.get('category')
    
    # Start with all unsold items
    items = Classified.objects.filter(is_sold=False).order_by('-posted_at')

    # Apply filter if a category is selected
    if category_filter:
        items = items.filter(category=category_filter)

    context = {
        'items': items,
        'active_category': category_filter # To highlight which one is active
    }
    return render(request, 'classifieds/classified_list.html', context)

@login_required(login_url='/admin/')
def classified_create(request):
    if request.method == 'POST':
        form = ClassifiedForm(request.POST, request.FILES)
        if form.is_valid():
            item = form.save(commit=False)
            item.seller = request.user
            item.save()
            return redirect('classified_list')
    else:
        form = ClassifiedForm()
    
    return render(request, 'classifieds/classified_form.html', {'form': form})

@login_required(login_url='/admin/')
def mark_sold(request, pk):
    item = get_object_or_404(Classified, pk=pk)
    if item.seller == request.user:
        item.is_sold = True
        item.save()
    return redirect('classified_list')