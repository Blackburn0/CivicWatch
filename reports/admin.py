from django.contrib import admin
from .models import Incident, StatusHistory

@admin.register(Incident)
class IncidentAdmin(admin.ModelAdmin):
    """
    Admin view for the Incident model.
    """
    list_display = ('title', 'category', 'status', 'reporter', 'created_at')
    list_filter = ('status', 'category', 'city')
    search_fields = ('title', 'description', 'reporter__username')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        (None, {'fields': ('title', 'description', 'reporter')}),
        ('Details', {'fields': ('category', 'status', 'image_url')}),
        ('Location', {'fields': ('city', 'latitude', 'longitude')}),
        ('Timestamps', {'fields': ('created_at', 'updated_at')}),
    )

@admin.register(StatusHistory)
class StatusHistoryAdmin(admin.ModelAdmin):
    """
    Admin view for the StatusHistory model.
    """
    list_display = ('incident', 'old_status', 'new_status', 'changed_by', 'changed_at')
    list_filter = ('new_status', 'old_status')
    search_fields = ('incident__title', 'changed_by__username')
    readonly_fields = ('changed_at',)