from django.contrib import admin
from .models import Event

@admin.register(Event)
class EventAdmin(admin.ModelAdmin): # <--- Check this line
    list_display = ('title', 'event_date', 'location', 'created_by')
    list_filter = ('event_date', 'location')
    search_fields = ('title', 'description')
    date_hierarchy = 'event_date'