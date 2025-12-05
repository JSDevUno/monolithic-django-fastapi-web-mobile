"""
JWT Authentication Middleware

Middleware that authenticates requests using JWT tokens from either:
1. httpOnly cookies (web applications)
2. Authorization header with Bearer token (mobile applications)

This dual approach supports multi-platform authentication.
"""
from typing import Optional
from django.contrib.auth import get_user_model
from django.contrib.auth.models import AnonymousUser
from django.utils.functional import SimpleLazyObject
from apps.authentication.services.jwt_service import JWTService

User = get_user_model()


def get_user_from_request(request):
    """
    Extract and validate user from JWT token in request.
    
    Checks in order:
    1. httpOnly cookie (JWT_AUTH_COOKIE setting)
    2. Authorization header (Bearer token)
    
    Args:
        request: Django/ASGI request object
        
    Returns:
        User instance or AnonymousUser
    """
    token = None
    
    # Try to get token from cookie first (web)
    from django.conf import settings
    cookie_name = getattr(settings, 'JWT_AUTH_COOKIE', 'access_token')
    token = request.COOKIES.get(cookie_name)
    
    # If not in cookie, check Authorization header (mobile)
    if not token:
        auth_header = request.META.get('HTTP_AUTHORIZATION', '')
        if auth_header.startswith('Bearer '):
            token = auth_header[7:]  # Remove 'Bearer ' prefix
    
    # Validate token and get user
    if token:
        user = JWTService.get_user_from_token(token)
        if user:
            return user
    
    # Return AnonymousUser if no valid token found
    return AnonymousUser()


class JWTAuthMiddleware:
    """
    Middleware for JWT authentication.
    
    Sets request.user based on JWT token from cookie or header.
    Only applies if user is not already authenticated (e.g., via Django session).
    Compatible with both Django and FastAPI via ASGI.
    """
    
    def __init__(self, get_response):
        self.get_response = get_response
    
    def __call__(self, request):
        """Process request and attach authenticated user."""
        # Check if user is already set and authenticated (e.g., by Django's AuthenticationMiddleware)
        # We need to check if user exists and is authenticated
        user_is_authenticated = False
        if hasattr(request, 'user'):
            try:
                # Force evaluation of lazy object
                user_is_authenticated = request.user.is_authenticated
            except (AttributeError, TypeError):
                pass
        
        # Only set user from JWT if not already authenticated
        # This allows Django Admin session auth to work
        if not user_is_authenticated:
            # Use SimpleLazyObject to defer user lookup until accessed
            request.user = SimpleLazyObject(lambda: get_user_from_request(request))
        
        response = self.get_response(request)
        return response
