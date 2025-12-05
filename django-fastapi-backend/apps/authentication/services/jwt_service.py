"""
JWT Service

Handles JWT token generation, validation, and refresh logic.
Supports both httpOnly cookies (web) and Bearer tokens (mobile).
"""
import jwt
import secrets
from datetime import datetime, timedelta, timezone as dt_timezone
from typing import Dict, Optional, Tuple
from django.conf import settings
from django.utils import timezone
from django.contrib.auth import get_user_model
from apps.authentication.models import RefreshToken, TokenBlacklist, UserSession

User = get_user_model()


class JWTService:
    """Service for JWT token operations."""
    
    @staticmethod
    def generate_access_token(user, device_info: Dict = None) -> str:
        """
        Generate access token (short-lived, 15 minutes).
        
        Args:
            user: User instance
            device_info: Optional device information
            
        Returns:
            str: JWT access token
        """
        expiry = timezone.now() + timedelta(
            minutes=settings.JWT_ACCESS_TOKEN_EXPIRE_MINUTES
        )
        
        payload = {
            'user_id': str(user.id),
            'email': user.email,
            'role': user.role,
            'token_type': 'access',
            'exp': expiry,
            'iat': timezone.now(),
            'is_verified': user.is_verified,
        }
        
        if device_info:
            payload['device_type'] = device_info.get('device_type', 'unknown')
        
        token = jwt.encode(
            payload,
            settings.JWT_SECRET_KEY,
            algorithm=settings.JWT_ALGORITHM
        )
        
        return token
    
    @staticmethod
    def generate_refresh_token(
        user,
        device_info: Dict = None,
        ip_address: str = None,
        user_agent: str = None
    ) -> Tuple[str, RefreshToken]:
        """
        Generate refresh token (long-lived, 7 days) and store in database.
        
        Args:
            user: User instance
            device_info: Device information dict
            ip_address: Client IP address
            user_agent: User agent string
            
        Returns:
            Tuple[str, RefreshToken]: Token string and RefreshToken instance
        """
        expiry = timezone.now() + timedelta(
            days=settings.JWT_REFRESH_TOKEN_EXPIRE_DAYS
        )
        
        payload = {
            'user_id': str(user.id),
            'token_type': 'refresh',
            'exp': expiry,
            'iat': timezone.now(),
            'jti': secrets.token_urlsafe(32),  # Unique token ID
        }
        
        token = jwt.encode(
            payload,
            settings.JWT_SECRET_KEY,
            algorithm=settings.JWT_ALGORITHM
        )
        
        # Store in database
        device_data = device_info or {}
        if ip_address:
            device_data['ip_address'] = ip_address
        if user_agent:
            device_data['user_agent'] = user_agent
        
        refresh_token_obj = RefreshToken.objects.create(
            user=user,
            token=token,
            device_info=device_data,
            expires_at=expiry
        )
        
        return token, refresh_token_obj
    
    @staticmethod
    def verify_token(token: str, token_type: str = 'access') -> Optional[Dict]:
        """
        Verify and decode JWT token.
        
        Args:
            token: JWT token string
            token_type: 'access' or 'refresh'
            
        Returns:
            Dict: Decoded token payload or None if invalid
        """
        try:
            # Check if token is blacklisted
            if TokenBlacklist.is_blacklisted(token):
                return None
            
            payload = jwt.decode(
                token,
                settings.JWT_SECRET_KEY,
                algorithms=[settings.JWT_ALGORITHM]
            )
            
            # Verify token type
            if payload.get('token_type') != token_type:
                return None
            
            return payload
            
        except jwt.ExpiredSignatureError:
            return None
        except jwt.InvalidTokenError:
            return None
    
    @staticmethod
    def refresh_access_token(refresh_token: str) -> Optional[Tuple[str, str]]:
        """
        Exchange refresh token for new access token.
        
        Args:
            refresh_token: Refresh token string
            
        Returns:
            Tuple[str, str]: New access and refresh tokens, or None if invalid
        """
        # Verify refresh token
        payload = JWTService.verify_token(refresh_token, 'refresh')
        if not payload:
            return None
        
        # Check if token exists in database and is valid
        try:
            token_obj = RefreshToken.objects.get(
                token=refresh_token,
                is_revoked=False
            )
            
            if not token_obj.is_valid:
                return None
            
            # Mark token as used
            token_obj.mark_used()
            
            # Get user
            user = token_obj.user
            
            # Generate new tokens
            new_access_token = JWTService.generate_access_token(
                user,
                device_info=token_obj.device_info
            )
            new_refresh_token, _ = JWTService.generate_refresh_token(
                user,
                device_info=token_obj.device_info
            )
            
            # Revoke old refresh token
            token_obj.revoke()
            
            return new_access_token, new_refresh_token
            
        except RefreshToken.DoesNotExist:
            return None
    
    @staticmethod
    def revoke_token(token: str, reason: str = 'logout'):
        """
        Revoke a token (add to blacklist).
        
        Args:
            token: Token to revoke
            reason: Reason for revocation
        """
        payload = JWTService.verify_token(token, token_type='access')
        if not payload:
            payload = JWTService.verify_token(token, token_type='refresh')
        
        if payload:
            user_id = payload.get('user_id')
            user = User.objects.filter(id=user_id).first()
            
            expiry = datetime.fromtimestamp(payload['exp'], tz=dt_timezone.utc)
            token_type = payload.get('token_type', 'access')
            
            TokenBlacklist.add_to_blacklist(
                token=token,
                token_type=token_type,
                user=user,
                reason=reason,
                expires_at=expiry
            )
    
    @staticmethod
    def revoke_all_user_tokens(user):
        """
        Revoke all tokens for a user.
        
        Args:
            user: User instance
        """
        # Revoke all refresh tokens
        RefreshToken.objects.filter(user=user, is_revoked=False).update(
            is_revoked=True
        )
        
        # Terminate all sessions
        UserSession.objects.filter(user=user, is_active=True).update(
            is_active=False
        )
    
    @staticmethod
    def create_session(
        user,
        refresh_token_obj: RefreshToken,
        ip_address: str,
        user_agent: str,
        device_type: str = 'unknown'
    ) -> UserSession:
        """
        Create a user session.
        
        Args:
            user: User instance
            refresh_token_obj: RefreshToken instance
            ip_address: Client IP
            user_agent: User agent string
            device_type: Type of device
            
        Returns:
            UserSession: Created session
        """
        session_token = secrets.token_urlsafe(32)
        expiry = refresh_token_obj.expires_at
        
        session = UserSession.objects.create(
            user=user,
            session_token=session_token,
            refresh_token=refresh_token_obj,
            ip_address=ip_address,
            user_agent=user_agent,
            device_type=device_type,
            expires_at=expiry
        )
        
        return session
    
    @staticmethod
    def get_user_from_token(token: str) -> Optional[User]:
        """
        Get user from access token.
        
        Args:
            token: Access token
            
        Returns:
            User: User instance or None
        """
        payload = JWTService.verify_token(token, 'access')
        if not payload:
            return None
        
        user_id = payload.get('user_id')
        try:
            return User.objects.get(id=user_id)
        except User.DoesNotExist:
            return None
