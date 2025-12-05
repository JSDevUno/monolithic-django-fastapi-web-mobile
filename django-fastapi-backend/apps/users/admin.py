"""
Enhanced Django Admin for User Management
"""
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.utils.translation import gettext_lazy as _
from apps.users.models import User


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    """Enhanced admin interface for User model."""
    
    list_display = ['email', 'username', 'role', 'is_verified', 'is_active', 'created_at']
    list_filter = ['role', 'is_verified', 'is_active', 'is_staff', 'created_at']
    search_fields = ['email', 'username', 'first_name', 'last_name']
    ordering = ['-created_at']
    
    fieldsets = (
        (None, {'fields': ('email', 'username', 'password')}),
        (_('Personal Info'), {'fields': ('first_name', 'last_name', 'phone', 'profile_picture')}),
        (_('Permissions'), {
            'fields': ('role', 'is_verified', 'is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions'),
        }),
        (_('Important Dates'), {'fields': ('last_login', 'date_joined', 'last_password_change')}),
        (_('Additional'), {'fields': ('preferences',)}),
    )
    
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'username', 'password1', 'password2', 'role'),
        }),
    )
    
    readonly_fields = ['last_login', 'date_joined', 'created_at', 'updated_at', 'last_password_change']
    
    actions = ['make_verified', 'make_unverified', 'assign_admin_role', 'assign_user_role']
    
    def make_verified(self, request, queryset):
        """Mark selected users as verified."""
        updated = queryset.update(is_verified=True)
        self.message_user(request, f'{updated} user(s) marked as verified.')
    make_verified.short_description = 'Mark selected users as verified'
    
    def make_unverified(self, request, queryset):
        """Mark selected users as unverified."""
        updated = queryset.update(is_verified=False)
        self.message_user(request, f'{updated} user(s) marked as unverified.')
    make_unverified.short_description = 'Mark selected users as unverified'
    
    def assign_admin_role(self, request, queryset):
        """Assign ADMIN role to selected users."""
        updated = queryset.update(role=User.ADMIN)
        self.message_user(request, f'{updated} user(s) assigned ADMIN role.')
    assign_admin_role.short_description = 'Assign ADMIN role'
    
    def assign_user_role(self, request, queryset):
        """Assign USER role to selected users."""
        updated = queryset.update(role=User.USER)
        self.message_user(request, f'{updated} user(s) assigned USER role.')
    assign_user_role.short_description = 'Assign USER role'
