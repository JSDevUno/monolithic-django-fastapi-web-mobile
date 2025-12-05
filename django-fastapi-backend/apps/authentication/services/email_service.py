"""
Email Service

Handles email sending for verification, password reset, and notifications.
"""
import secrets
from typing import Optional
from django.core.mail import send_mail
from django.conf import settings
from django.contrib.auth import get_user_model
from django.utils import timezone
from datetime import timedelta

User = get_user_model()


class EmailService:
    """Service for sending emails."""
    
    @staticmethod
    def send_verification_email(user):
        """
        Send email verification link to user.
        
        Args:
            user: User instance
        """
        # Generate verification token (simplified - use JWT in production)
        token = secrets.token_urlsafe(32)
        
        # Store token (you'd want to save this to database with expiry)
        # For now, we'll use a simple approach
        
        verification_link = f"{settings.BACKEND_URL}/api/v1/auth/verify-email?token={token}"
        
        subject = "Verify Your Email Address"
        message = f"""
        Hello {user.get_full_name()},
        
        Please verify your email address by clicking the link below:
        
        {verification_link}
        
        This link will expire in 24 hours.
        
        If you didn't create an account, please ignore this email.
        
        Best regards,
        The Team
        """
        
        send_mail(
            subject=subject,
            message=message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[user.email],
            fail_silently=False,
        )
    
    @staticmethod
    def send_password_reset_email(user):
        """
        Send password reset link to user.
        
        Args:
            user: User instance
        """
        # Generate reset token
        token = secrets.token_urlsafe(32)
        
        # TODO: Store token in database with expiry
        
        reset_link = f"{settings.FRONTEND_URL}/reset-password?token={token}"
        
        subject = "Password Reset Request"
        message = f"""
        Hello {user.get_full_name()},
        
        You requested to reset your password. Click the link below:
        
        {reset_link}
        
        This link will expire in 1 hour.
        
        If you didn't request this, please ignore this email.
        
        Best regards,
        The Team
        """
        
        send_mail(
            subject=subject,
            message=message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[user.email],
            fail_silently=False,
        )
    
    @staticmethod
    def send_welcome_email(user):
        """
        Send welcome email to new user.
        
        Args:
            user: User instance
        """
        subject = "Welcome to Our Platform!"
        message = f"""
        Hello {user.get_full_name()},
        
        Welcome to our platform! We're excited to have you here.
        
        Get started by exploring our features and setting up your profile.
        
        If you have any questions, feel free to reach out to our support team.
        
        Best regards,
        The Team
        """
        
        send_mail(
            subject=subject,
            message=message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[user.email],
            fail_silently=False,
        )
    
    @staticmethod
    def send_password_changed_email(user):
        """
        Notify user that password was changed.
        
        Args:
            user: User instance
        """
        subject = "Password Changed"
        message = f"""
        Hello {user.get_full_name()},
        
        Your password was recently changed.
        
        If you made this change, no action is needed.
        
        If you didn't change your password, please contact support immediately.
        
        Best regards,
        The Team
        """
        
        send_mail(
            subject=subject,
            message=message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[user.email],
            fail_silently=False,
        )
