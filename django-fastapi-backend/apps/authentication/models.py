"""
Authentication Models

Models for JWT token management, user sessions, and token blacklisting.
"""
import uuid
from django.db import models
from django.contrib.auth import get_user_model
from django.utils import timezone
from apps.core.models import BaseModel

User = get_user_model()


class RefreshToken(BaseModel):
    """
    Refresh token for JWT authentication.
    
    Stores refresh tokens in database for validation and revocation.
    Each token is tied to a specific user and device.
    """
    
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='refresh_tokens',
        help_text="User who owns this refresh token"
    )
    
    token = models.TextField(
        unique=True,
        db_index=True,
        help_text="JWT refresh token string"
    )
    
    device_info = models.JSONField(
        default=dict,
        blank=True,
        help_text="Device information (type, OS, browser, etc.)"
    )
    
    expires_at = models.DateTimeField(
        db_index=True,
        help_text="When this token expires"
    )
    
    is_revoked = models.BooleanField(
        default=False,
        db_index=True,
        help_text="Whether this token has been revoked"
    )
    
    revoked_at = models.DateTimeField(
        null=True,
        blank=True,
        help_text="When this token was revoked"
    )
    
    last_used_at = models.DateTimeField(
        null=True,
        blank=True,
        help_text="When this token was last used"
    )
    
    use_count = models.IntegerField(
        default=0,
        help_text="Number of times this token has been used"
    )
    
    class Meta:
        db_table = 'refresh_tokens'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['user', 'is_revoked']),
            models.Index(fields=['expires_at']),
            models.Index(fields=['token']),
        ]
        verbose_name = 'Refresh Token'
        verbose_name_plural = 'Refresh Tokens'
    
    def __str__(self) -> str:
        """String representation of the refresh token."""
        return f"{self.user.email} - {self.device_info.get('device_type', 'unknown')}"
    
    @property
    def is_valid(self) -> bool:
        """Check if token is valid (not expired and not revoked)."""
        return (
            not self.is_revoked and
            self.expires_at > timezone.now() and
            self.deleted_at is None
        )
    
    @property
    def is_expired(self) -> bool:
        """Check if token is expired."""
        return self.expires_at <= timezone.now()
    
    def revoke(self, reason: str = None):
        """
        Revoke this refresh token.
        
        Args:
            reason: Optional reason for revocation
        """
        self.is_revoked = True
        self.revoked_at = timezone.now()
        self.save(update_fields=['is_revoked', 'revoked_at'])
    
    def mark_used(self):
        """Mark token as used and increment use count."""
        self.last_used_at = timezone.now()
        self.use_count += 1
        self.save(update_fields=['last_used_at', 'use_count'])


class UserSession(BaseModel):
    """
    User session tracking.
    
    Tracks active user sessions across different devices.
    Linked to refresh tokens for session management.
    """
    
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='sessions',
        help_text="User who owns this session"
    )
    
    session_token = models.CharField(
        max_length=255,
        unique=True,
        db_index=True,
        help_text="Unique session identifier"
    )
    
    refresh_token = models.OneToOneField(
        RefreshToken,
        on_delete=models.CASCADE,
        related_name='session',
        null=True,
        blank=True,
        help_text="Associated refresh token"
    )
    
    ip_address = models.GenericIPAddressField(
        null=True,
        blank=True,
        help_text="IP address of the session"
    )
    
    user_agent = models.TextField(
        blank=True,
        default='',
        help_text="User agent string"
    )
    
    device_type = models.CharField(
        max_length=50,
        default='unknown',
        help_text="Device type (web, mobile, tablet, etc.)"
    )
    
    is_active = models.BooleanField(
        default=True,
        db_index=True,
        help_text="Whether this session is currently active"
    )
    
    last_activity = models.DateTimeField(
        auto_now=True,
        help_text="Last activity timestamp"
    )
    
    expires_at = models.DateTimeField(
        help_text="When this session expires"
    )
    
    class Meta:
        db_table = 'user_sessions'
        ordering = ['-last_activity']
        indexes = [
            models.Index(fields=['user', 'is_active']),
            models.Index(fields=['session_token']),
            models.Index(fields=['expires_at']),
        ]
        verbose_name = 'User Session'
        verbose_name_plural = 'User Sessions'
    
    def __str__(self) -> str:
        """String representation of the session."""
        return f"{self.user.email} - {self.device_type} - {self.ip_address}"
    
    @property
    def is_valid(self) -> bool:
        """Check if session is valid."""
        return (
            self.is_active and
            self.expires_at > timezone.now() and
            self.deleted_at is None
        )
    
    @property
    def is_expired(self) -> bool:
        """Check if session is expired."""
        return self.expires_at <= timezone.now()
    
    def terminate(self):
        """Terminate this session."""
        self.is_active = False
        self.save(update_fields=['is_active'])
        
        # Also revoke associated refresh token
        if self.refresh_token and not self.refresh_token.is_revoked:
            self.refresh_token.revoke(reason='session_terminated')
    
    def update_activity(self):
        """Update last activity timestamp."""
        self.last_activity = timezone.now()
        self.save(update_fields=['last_activity'])


class TokenBlacklist(BaseModel):
    """
    Blacklisted tokens.
    
    Stores revoked tokens to prevent their reuse.
    Tokens are automatically cleaned up after expiry.
    """
    
    REASON_CHOICES = [
        ('logout', 'User Logout'),
        ('password_change', 'Password Changed'),
        ('security', 'Security Concern'),
        ('expired', 'Token Expired'),
        ('revoked', 'Manually Revoked'),
        ('session_terminated', 'Session Terminated'),
        ('other', 'Other'),
    ]
    
    token = models.TextField(
        unique=True,
        db_index=True,
        help_text="Blacklisted token string"
    )
    
    token_type = models.CharField(
        max_length=20,
        choices=[
            ('access', 'Access Token'),
            ('refresh', 'Refresh Token'),
        ],
        default='access',
        help_text="Type of token"
    )
    
    user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='blacklisted_tokens',
        help_text="User who owned this token"
    )
    
    reason = models.CharField(
        max_length=50,
        choices=REASON_CHOICES,
        default='other',
        help_text="Reason for blacklisting"
    )
    
    expires_at = models.DateTimeField(
        db_index=True,
        help_text="When this token would have expired (for cleanup)"
    )
    
    blacklisted_at = models.DateTimeField(
        auto_now_add=True,
        help_text="When this token was blacklisted"
    )
    
    class Meta:
        db_table = 'token_blacklist'
        ordering = ['-blacklisted_at']
        indexes = [
            models.Index(fields=['token']),
            models.Index(fields=['user', 'blacklisted_at']),
            models.Index(fields=['expires_at']),
        ]
        verbose_name = 'Blacklisted Token'
        verbose_name_plural = 'Blacklisted Tokens'
    
    def __str__(self) -> str:
        """String representation of the blacklisted token."""
        user_str = self.user.email if self.user else 'Unknown'
        return f"{user_str} - {self.get_token_type_display()} - {self.get_reason_display()}"
    
    @classmethod
    def is_blacklisted(cls, token: str) -> bool:
        """
        Check if a token is blacklisted.
        
        Args:
            token: Token string to check
            
        Returns:
            bool: True if blacklisted, False otherwise
        """
        return cls.objects.filter(
            token=token,
            expires_at__gt=timezone.now()
        ).exists()
    
    @classmethod
    def add_to_blacklist(
        cls,
        token: str,
        token_type: str = 'access',
        user = None,
        reason: str = 'other',
        expires_at = None
    ):
        """
        Add a token to the blacklist.
        
        Args:
            token: Token string
            token_type: 'access' or 'refresh'
            user: User instance (optional)
            reason: Reason for blacklisting
            expires_at: Token expiry datetime
            
        Returns:
            TokenBlacklist: Created instance
        """
        if expires_at is None:
            # Default to 7 days from now if not provided
            from datetime import timedelta
            expires_at = timezone.now() + timedelta(days=7)
        
        return cls.objects.create(
            token=token,
            token_type=token_type,
            user=user,
            reason=reason,
            expires_at=expires_at
        )
    
    @classmethod
    def cleanup_expired(cls):
        """
        Remove expired tokens from blacklist.
        
        Returns:
            int: Number of tokens removed
        """
        deleted_count, _ = cls.objects.filter(
            expires_at__lt=timezone.now()
        ).delete()
        return deleted_count
