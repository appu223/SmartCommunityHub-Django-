from django.shortcuts import render, redirect,get_object_or_404
from django.utils import timezone
from django.contrib.auth.decorators import login_required
from .models import Event
from .forms import EventForm

def event_list(request):
    # ORM Query: Get events where date is today or future, ordered by date
    events = Event.objects.filter(event_date__gte=timezone.now()).order_by('event_date')
    return render(request, 'events/event_list.html', {'events': events})

@login_required(login_url='/admin/') # Redirects to admin login if not logged in
def event_create(request):
    if request.method == 'POST':
        form = EventForm(request.POST)
        if form.is_valid():
            event = form.save(commit=False)
            event.created_by = request.user  # Assign logged-in user
            event.save()
            return redirect('event_list')
    else:
        form = EventForm()
    
    return render(request, 'events/event_form.html', {'form': form})
def event_detail(request, pk):
    event = get_object_or_404(Event, pk=pk)
    return render(request, 'events/event_detail.html', {'event': event})