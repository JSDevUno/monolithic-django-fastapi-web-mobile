"""
DRF Authentication Backend

Django REST Framework authentication backend for JWT tokens.
"""
from rest_framework import authentication, exceptions
from django.contrib.auth import get_user_model
from apps.authentication.services.jwt_service import JWTService

User = get_user_model()


class JWTAuthentication(authentication.BaseAuthentication):
    """
    JWT authentication backend for Django REST Framework.
    
    Supports both:
    - httpOnly cookies (web)
    - Authorization header with Bearer token (mobile)
    """
    
    keyword = 'Bearer'
    
    def authenticate(self, request):
        """
        Authenticate request using JWT token.
        
        Returns:
            Tuple[User, token] or None
        """
        token = self.get_token_from_request(request)
        
        if not token:
            return None
        
        return self.authenticate_credentials(token)
    
    def get_token_from_request(self, request):
        """Extract token from cookie or Authorization header."""
        # Try cookie first
        from django.conf import settings
        cookie_name = getattr(settings, 'JWT_AUTH_COOKIE', 'access_token')
        token = request.COOKIES.get(cookie_name)
        
        if token:
            return token
        
        # Try Authorization header
        auth_header = authentication.get_authorization_header(request).decode('utf-8')
        
        if not auth_header:
            return None
        
        try:
            keyword, token = auth_header.split()
            if keyword.lower() != self.keyword.lower():
                return None
            return token
        except ValueError:
            return None
    
    def authenticate_credentials(self, token):
        """
        Validate token and return user.
        
        Args:
            token: JWT token string
            
        Returns:
            Tuple[User, token]
            
        Raises:
            AuthenticationFailed: If token is invalid
        """
        user = JWTService.get_user_from_token(token)
        
        if not user:
            raise exceptions.AuthenticationFailed('Invalid or expired token')
        
        if not user.is_active:
            raise exceptions.AuthenticationFailed('User account is disabled')
        
        return user, token
    
    def authenticate_header(self, request):
        """
        Return WWW-Authenticate header value.
        """
        return self.keyword
