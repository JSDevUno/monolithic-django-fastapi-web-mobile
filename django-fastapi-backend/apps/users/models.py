"""
User Model

Extended Django User model with additional fields and role-based permissions.
"""
import uuid
from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.db import models
from django.utils.translation import gettext_lazy as _
from django.core.validators import RegexValidator


class UserManager(BaseUserManager):
    """Custom user manager for email-based authentication."""
    
    def create_user(self, email, password=None, **extra_fields):
        """Create and save a regular user."""
        if not email:
            raise ValueError(_('The Email field must be set'))
        
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user
    
    def create_superuser(self, email, password=None, **extra_fields):
        """Create and save a superuser."""
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_verified', True)
        extra_fields.setdefault('role', User.SUPER_ADMIN)
        
        if extra_fields.get('is_staff') is not True:
            raise ValueError(_('Superuser must have is_staff=True.'))
        if extra_fields.get('is_superuser') is not True:
            raise ValueError(_('Superuser must have is_superuser=True.'))
        
        return self.create_user(email, password, **extra_fields)
    
    def by_role(self, role):
        """Get users by role."""
        return self.filter(role=role)
    
    def admins(self):
        """Get all admin users."""
        return self.filter(role__in=[User.SUPER_ADMIN, User.ADMIN])
    
    def verified_users(self):
        """Get all verified users."""
        return self.filter(is_verified=True)


class User(AbstractUser):
    """
    Custom User model extending Django's AbstractUser.
    
    Features:
    - Email-based authentication (instead of username)
    - Role-based access control
    - Email verification status
    - Profile picture
    - User preferences (JSON field)
    - Phone number (optional)
    - Last password change tracking
    """
    
    # Role choices
    SUPER_ADMIN = 'SUPER_ADMIN'
    ADMIN = 'ADMIN'
    STAFF = 'STAFF'
    USER = 'USER'
    GUEST = 'GUEST'
    
    ROLE_CHOICES = [
        (SUPER_ADMIN, _('Super Admin')),
        (ADMIN, _('Admin')),
        (STAFF, _('Staff')),
        (USER, _('User')),
        (GUEST, _('Guest')),
    ]
    
    # Override id to use UUID
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )
    
    # Email as primary identifier
    email = models.EmailField(
        _('email address'),
        unique=True,
        db_index=True,
        error_messages={
            'unique': _("A user with that email already exists."),
        },
    )
    
    # Username is optional, can be same as email
    username = models.CharField(
        _('username'),
        max_length=150,
        unique=True,
        help_text=_('Required. 150 characters or fewer. Letters, digits and @/./+/-/_ only.'),
        validators=[AbstractUser.username_validator],
    )
    
    # Role field
    role = models.CharField(
        _('role'),
        max_length=20,
        choices=ROLE_CHOICES,
        default=USER,
        db_index=True,
        help_text=_('User role for permission control')
    )
    
    # Email verification
    is_verified = models.BooleanField(
        _('email verified'),
        default=False,
        help_text=_('Designates whether this user has verified their email address.')
    )
    
    # Phone number (optional)
    phone_regex = RegexValidator(
        regex=r'^\+?1?\d{9,15}$',
        message=_("Phone number must be entered in the format: '+999999999'. Up to 15 digits allowed.")
    )
    phone = models.CharField(
        _('phone number'),
        validators=[phone_regex],
        max_length=17,
        blank=True,
        null=True,
        help_text=_('Optional phone number')
    )
    
    # Profile picture
    profile_picture = models.ImageField(
        _('profile picture'),
        upload_to='profiles/%Y/%m/',
        blank=True,
        null=True,
        help_text=_('User profile picture')
    )
    
    # User preferences (JSON)
    preferences = models.JSONField(
        _('preferences'),
        default=dict,
        blank=True,
        help_text=_('User preferences and settings (JSON format)')
    )
    
    # Password tracking
    last_password_change = models.DateTimeField(
        _('last password change'),
        null=True,
        blank=True,
        help_text=_('When the user last changed their password')
    )
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    # Soft delete
    deleted_at = models.DateTimeField(
        null=True,
        blank=True,
        help_text=_('When the user was deleted (soft delete)')
    )
    
    # ID Verification fields
    id_document = models.ImageField(
        _('ID document'),
        upload_to='id_documents/%Y/%m/',
        blank=True,
        null=True,
        help_text=_('Government-issued ID for verification')
    )
    
    id_document_type = models.CharField(
        _('ID document type'),
        max_length=50,
        blank=True,
        choices=[
            ('passport', 'Passport'),
            ('drivers_license', "Driver's License"),
            ('national_id', 'National ID'),
            ('other', 'Other'),
        ]
    )
    
    id_verification_status = models.CharField(
        _('ID verification status'),
        max_length=20,
        default='not_submitted',
        choices=[
            ('not_submitted', 'Not Submitted'),
            ('pending', 'Pending Review'),
            ('approved', 'Approved'),
            ('rejected', 'Rejected'),
        ]
    )
    
    id_submitted_at = models.DateTimeField(
        _('ID submitted at'),
        blank=True,
        null=True
    )
    
    id_reviewed_at = models.DateTimeField(
        _('ID reviewed at'),
        blank=True,
        null=True
    )
    
    id_reviewed_by = models.ForeignKey(
        'self',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='reviewed_ids',
        help_text=_('Admin who reviewed the ID')
    )
    
    id_rejection_reason = models.TextField(
        _('ID rejection reason'),
        blank=True,
        help_text=_('Reason for ID rejection')
    )
    
    # Use email as the unique identifier
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']  # Required when creating superuser
    
    objects = UserManager()
    
    class Meta:
        db_table = 'users'
        verbose_name = _('user')
        verbose_name_plural = _('users')
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['email']),
            models.Index(fields=['role']),
            models.Index(fields=['is_verified']),
            models.Index(fields=['created_at']),
        ]
    
    def __str__(self) -> str:
        """String representation of the user."""
        return self.email
    
    def get_full_name(self) -> str:
        """Return the first_name plus the last_name, with a space in between."""
        full_name = f'{self.first_name} {self.last_name}'.strip()
        return full_name or self.email
    
    def get_short_name(self) -> str:
        """Return the short name for the user."""
        return self.first_name or self.email.split('@')[0]
    
    @property
    def is_admin(self) -> bool:
        """Check if user is an admin."""
        return self.role in [self.SUPER_ADMIN, self.ADMIN]
    
    @property
    def is_staff_member(self) -> bool:
        """Check if user is staff or above."""
        return self.role in [self.SUPER_ADMIN, self.ADMIN, self.STAFF]
    
    def has_role(self, role: str) -> bool:
        """Check if user has a specific role."""
        return self.role == role
    
    def has_any_role(self, roles: list) -> bool:
        """Check if user has any of the specified roles."""
        return self.role in roles
    
    def can_manage_users(self) -> bool:
        """Check if user can manage other users."""
        return self.role in [self.SUPER_ADMIN, self.ADMIN]
    
    def can_access_admin(self) -> bool:
        """Check if user can access admin panel."""
        return self.role in [self.SUPER_ADMIN, self.ADMIN, self.STAFF]
