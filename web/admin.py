from django.contrib import admin
from .models import Record

@admin.register(Record)
class RecordAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'email', 'phone', 'city', 'state', 'created_at')
    list_filter = ('created_at', 'state', 'city')
    search_fields = ('first_name', 'last_name', 'email', 'phone', 'address', 'city')
    ordering = ('-created_at',)
    readonly_fields = ('created_at',)
    
    fieldsets = (
        ('Personal Information', {
            'fields': ('first_name', 'last_name', 'email', 'phone')
        }),
        ('Address Details', {
            'fields': ('address', 'city', 'state', 'zipcode')
        }),
        ('Metadata', {
            'fields': ('created_at',)
        }),
    )
