from django.contrib import admin
from .models import Classified

@admin.register(Classified)
class ClassifiedAdmin(admin.ModelAdmin): # <--- Check this line
    list_display = ('item_name', 'price', 'seller', 'category', 'is_sold', 'posted_at')
    list_filter = ('category', 'is_sold')
    search_fields = ('item_name', 'description')
    list_editable = ('is_sold',)