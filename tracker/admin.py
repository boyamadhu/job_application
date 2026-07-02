from django.contrib import admin
from .models import JobApplication


@admin.register(JobApplication)
class JobApplicationAdmin(admin.ModelAdmin):
    list_display = ('company_name', 'role', 'status', 'date_applied', 'follow_up_date', 'user')
    list_filter = ('status',)
    search_fields = ('company_name', 'role')
