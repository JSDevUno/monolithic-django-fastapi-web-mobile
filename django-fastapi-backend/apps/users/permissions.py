"""
Role-Based Permissions

Permission classes for Django REST Framework based on user roles.
"""
from rest_framework import permissions


class IsSuperAdmin(permissions.BasePermission):
    """Only SUPER_ADMIN role can access."""
    
    message = 'Only super administrators can perform this action.'
    
    def has_permission(self, request, view):
        return (
            request.user and
            request.user.is_authenticated and
            request.user.role == 'SUPER_ADMIN'
        )


class IsAdmin(permissions.BasePermission):
    """ADMIN or SUPER_ADMIN can access."""
    
    message = 'Only administrators can perform this action.'
    
    def has_permission(self, request, view):
        return (
            request.user and
            request.user.is_authenticated and
            request.user.role in ['SUPER_ADMIN', 'ADMIN']
        )


class IsStaffOrAbove(permissions.BasePermission):
    """STAFF, ADMIN, or SUPER_ADMIN can access."""
    
    message = 'Only staff members and administrators can perform this action.'
    
    def has_permission(self, request, view):
        return (
            request.user and
            request.user.is_authenticated and
            request.user.role in ['SUPER_ADMIN', 'ADMIN', 'STAFF']
        )


class IsOwnerOrAdmin(permissions.BasePermission):
    """
    Object-level permission to only allow owners or admins to edit.
    Assumes the model instance has a `user` attribute.
    """
    
    message = 'You can only modify your own objects.'
    
    def has_object_permission(self, request, view, obj):
        # Admins can access anything
        if request.user.role in ['SUPER_ADMIN', 'ADMIN']:
            return True
        
        # Check if user owns the object
        if hasattr(obj, 'user'):
            return obj.user == request.user
        
        # If object is a User instance
        if hasattr(obj, 'email'):
            return obj == request.user
        
        return False


class IsVerified(permissions.BasePermission):
    """Only verified users can access."""
    
    message = 'You must verify your email address first.'
    
    def has_permission(self, request, view):
        return (
            request.user and
            request.user.is_authenticated and
            request.user.is_verified
        )


class ReadOnly(permissions.BasePermission):
    """Allow read-only access to anyone."""
    
    def has_permission(self, request, view):
        return request.method in permissions.SAFE_METHODS
