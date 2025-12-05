"""Core admin."""
from django.contrib import admin
from apps.core.models import AuditLog


@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):
    """Admin for audit logs."""
    
    list_display = ['user', 'action', 'resource_type', 'resource_id', 'timestamp', 'ip_address']
    list_filter = ['action', 'resource_type', 'timestamp']
    search_fields = ['user__email', 'resource_id', 'ip_address']
    readonly_fields = ['user', 'action', 'resource_type', 'resource_id', 'changes', 
                      'ip_address', 'user_agent', 'timestamp']
    
    def has_add_permission(self, request):
        return False
    
    def has_change_permission(self, request, obj=None):
        return False
    
    def has_delete_permission(self, request, obj=None):
        # Only superusers can delete audit logs
        return request.user.is_superuser
