from django.contrib import admin
from .models import LeaveRequest

@admin.register(LeaveRequest)
class LeaveAdmin(admin.ModelAdmin):
    list_display = ('employee', 'status')
    list_filter = ('status',)
