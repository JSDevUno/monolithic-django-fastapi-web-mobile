"""Authentication app signals."""
from django.db.models.signals import post_save
from django.dispatch import receiver
from apps.authentication.models import RefreshToken, UserSession
from apps.core.models import AuditLog


@receiver(post_save, sender=UserSession)
def log_session_creation(sender, instance, created, **kwargs):
    """Log when a new session is created."""
    if created:
        AuditLog.log_action(
            action='LOGIN',
            resource_type='UserSession',
            resource_id=str(instance.id),
            user=instance.user,
            ip_address=instance.ip_address,
            user_agent=instance.user_agent
        )
