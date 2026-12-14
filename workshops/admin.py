from django.contrib import admin
from .models import Workshop, Registration

class RegistrationInline(admin.TabularInline):
    model = Registration
    extra = 0
    fields = ('registration_id', 'full_name', 'email', 'phone', 'status', 'submitted_at')
    readonly_fields = ('registration_id', 'submitted_at')

@admin.register(Workshop)
class WorkshopAdmin(admin.ModelAdmin):
    list_display = ('workshop_code', 'title', 'scheduled_date', 'registration_open')
    search_fields = ('workshop_code', 'title')
    list_filter = ('registration_open', 'scheduled_date')
    inlines = [RegistrationInline]

@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):
    list_display = ('registration_id', 'full_name', 'workshop', 'status', 'submitted_at')
    search_fields = ('registration_id', 'full_name', 'email')
    list_filter = ('workshop', 'status')
    readonly_fields = ('registration_id', 'submitted_at')
    list_editable = ('status',)
