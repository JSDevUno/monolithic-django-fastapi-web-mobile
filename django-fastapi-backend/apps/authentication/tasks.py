"""
Celery Tasks for Authentication

Background tasks for sending emails and cleanup operations.
"""
from celery import shared_task
from django.contrib.auth import get_user_model
from django.utils import timezone
from datetime import timedelta
from apps.authentication.models import RefreshToken, TokenBlacklist
from apps.authentication.services.email_service import EmailService

User = get_user_model()


@shared_task
def send_verification_email_task(user_id):
    """
    Send email verification link (async).
    
    Args:
        user_id: User UUID
    """
    try:
        user = User.objects.get(id=user_id)
        EmailService.send_verification_email(user)
    except User.DoesNotExist:
        pass


@shared_task
def send_password_reset_email_task(user_id):
    """
    Send password reset email (async).
    
    Args:
        user_id: User UUID
    """
    try:
        user = User.objects.get(id=user_id)
        EmailService.send_password_reset_email(user)
    except User.DoesNotExist:
        pass


@shared_task
def send_welcome_email_task(user_id):
    """
    Send welcome email (async).
    
    Args:
        user_id: User UUID
    """
    try:
        user = User.objects.get(id=user_id)
        EmailService.send_welcome_email(user)
    except User.DoesNotExist:
        pass


@shared_task
def cleanup_expired_tokens():
    """
    Clean up expired refresh tokens and blacklisted tokens.
    
    Should run daily via Celery Beat.
    """
    now = timezone.now()
    
    # Delete expired refresh tokens
    expired_refresh = RefreshToken.objects.filter(expires_at__lt=now).delete()
    
    # Delete expired blacklisted tokens
    expired_blacklist = TokenBlacklist.objects.filter(expires_at__lt=now).delete()
    
    return {
        'expired_refresh_tokens': expired_refresh[0],
        'expired_blacklisted_tokens': expired_blacklist[0]
    }


@shared_task
def cleanup_inactive_sessions():
    """
    Clean up inactive sessions older than 30 days.
    
    Should run weekly via Celery Beat.
    """
    from apps.authentication.models import UserSession
    
    cutoff_date = timezone.now() - timedelta(days=30)
    deleted = UserSession.objects.filter(
        is_active=False,
        updated_at__lt=cutoff_date
    ).delete()
    
    return {'inactive_sessions_deleted': deleted[0]}
