from django.contrib import admin
from .models import Profile

# CORRECTED LINE BELOW:
@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):  # <--- Was admin.site.ModelAdmin (Wrong)
    list_display = ('user', 'block_no', 'flat_no', 'phone')
    search_fields = ('user__username', 'block_no', 'flat_no')
    list_filter = ('block_no',)