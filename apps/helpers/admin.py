from django.contrib import admin
from .models import Helper

@admin.register(Helper)
class HelperAdmin(admin.ModelAdmin): # <--- Check this line
    list_display = ('name', 'profession', 'phone', 'joined_at')
    list_filter = ('profession',)
    search_fields = ('name', 'phone')