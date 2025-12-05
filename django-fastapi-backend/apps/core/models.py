"""
Core Models

Base models and utilities used throughout the application.
"""
import uuid
from django.db import models
from django.contrib.auth import get_user_model
from django.utils import timezone


class SoftDeleteManager(models.Manager):
    """Manager that excludes soft-deleted objects by default."""
    
    def get_queryset(self):
        """Return queryset excluding soft-deleted objects."""
        return super().get_queryset().filter(deleted_at__isnull=True)
    
    def with_deleted(self):
        """Return queryset including soft-deleted objects."""
        return super().get_queryset()
    
    def deleted_only(self):
        """Return only soft-deleted objects."""
        return super().get_queryset().filter(deleted_at__isnull=False)


class BaseModel(models.Model):
    """
    Abstract base model with common fields for all models.
    
    Provides:
    - UUID primary key
    - Timestamps (created_at, updated_at)
    - Soft delete functionality (deleted_at)
    """
    
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
        help_text="Unique identifier (UUID)"
    )
    
    created_at = models.DateTimeField(
        auto_now_add=True,
        db_index=True,
        help_text="Timestamp when the record was created"
    )
    
    updated_at = models.DateTimeField(
        auto_now=True,
        help_text="Timestamp when the record was last updated"
    )
    
    deleted_at = models.DateTimeField(
        null=True,
        blank=True,
        db_index=True,
        help_text="Timestamp when the record was soft-deleted (null if not deleted)"
    )
    
    # Managers
    objects = SoftDeleteManager()
    all_objects = models.Manager()  # Includes deleted objects
    
    class Meta:
        abstract = True
        ordering = ['-created_at']
    
    def soft_delete(self):
        """Soft delete the object by setting deleted_at timestamp."""
        self.deleted_at = timezone.now()
        self.save(update_fields=['deleted_at'])
    
    def restore(self):
        """Restore a soft-deleted object."""
        self.deleted_at = None
        self.save(update_fields=['deleted_at'])
    
    @property
    def is_deleted(self) -> bool:
        """Check if object is soft-deleted."""
        return self.deleted_at is not None


class AuditLog(BaseModel):
    """
    Audit log for tracking significant actions in the system.
    
    Tracks:
    - Who performed the action
    - What action was performed
    - What resource was affected
    - What changed (before/after)
    - When it happened
    - From where (IP address, user agent)
    """
    
    ACTION_CHOICES = [
        ('CREATE', 'Create'),
        ('UPDATE', 'Update'),
        ('DELETE', 'Delete'),
        ('LOGIN', 'Login'),
        ('LOGOUT', 'Logout'),
        ('PASSWORD_CHANGE', 'Password Change'),
        ('PASSWORD_RESET', 'Password Reset'),
        ('EMAIL_VERIFIED', 'Email Verified'),
        ('ROLE_CHANGED', 'Role Changed'),
        ('PERMISSION_GRANTED', 'Permission Granted'),
        ('PERMISSION_REVOKED', 'Permission Revoked'),
        ('FILE_UPLOAD', 'File Upload'),
        ('FILE_DELETE', 'File Delete'),
        ('OTHER', 'Other'),
    ]
    
    user = models.ForeignKey(
        'users.User',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='audit_logs',
        help_text="User who performed the action"
    )
    
    action = models.CharField(
        max_length=50,
        choices=ACTION_CHOICES,
        db_index=True,
        help_text="Type of action performed"
    )
    
    resource_type = models.CharField(
        max_length=100,
        db_index=True,
        help_text="Type of resource affected (e.g., 'User', 'Post')"
    )
    
    resource_id = models.CharField(
        max_length=255,
        db_index=True,
        help_text="ID of the affected resource"
    )
    
    changes = models.JSONField(
        default=dict,
        blank=True,
        help_text="JSON object containing old and new values"
    )
    
    ip_address = models.GenericIPAddressField(
        null=True,
        blank=True,
        help_text="IP address of the request"
    )
    
    user_agent = models.TextField(
        blank=True,
        default='',
        help_text="User agent string from the request"
    )
    
    timestamp = models.DateTimeField(
        auto_now_add=True,
        db_index=True,
        help_text="When the action occurred"
    )
    
    class Meta:
        db_table = 'audit_logs'
        ordering = ['-timestamp']
        indexes = [
            models.Index(fields=['user', 'timestamp']),
            models.Index(fields=['resource_type', 'resource_id']),
            models.Index(fields=['action', 'timestamp']),
        ]
        verbose_name = 'Audit Log'
        verbose_name_plural = 'Audit Logs'
    
    def __str__(self) -> str:
        """String representation of the audit log."""
        user_str = self.user.email if self.user else 'Anonymous'
        return f"{user_str} - {self.get_action_display()} - {self.resource_type}:{self.resource_id}"
    
    @classmethod
    def log_action(
        cls,
        action: str,
        resource_type: str,
        resource_id: str,
        user=None,
        changes: dict = None,
        ip_address: str = None,
        user_agent: str = None
    ):
        """
        Convenience method to create an audit log entry.
        
        Args:
            action: Action type (from ACTION_CHOICES)
            resource_type: Type of resource being affected
            resource_id: ID of the resource
            user: User performing the action (optional)
            changes: Dictionary of changes (optional)
            ip_address: IP address of the request (optional)
            user_agent: User agent string (optional)
        
        Returns:
            AuditLog: Created audit log instance
        """
        return cls.objects.create(
            user=user,
            action=action,
            resource_type=resource_type,
            resource_id=str(resource_id),
            changes=changes or {},
            ip_address=ip_address,
            user_agent=user_agent or ''
        )
