"""
User Signals

Signal handlers for user-related events.
"""
from django.db.models.signals import post_save, pre_save
from django.dispatch import receiver
from django.utils import timezone
from apps.users.models import User
from apps.core.models import AuditLog


@receiver(post_save, sender=User)
def user_post_save(sender, instance, created, **kwargs):
    """
    Signal handler for post-save User events.
    
    Actions:
    - Log user creation in audit log
    - Send welcome email (if created)
    - Log role changes
    """
    if created:
        # Log user creation
        AuditLog.log_action(
            action='CREATE',
            resource_type='User',
            resource_id=str(instance.id),
            user=None,  # System action
            changes={'email': instance.email, 'role': instance.role}
        )


@receiver(pre_save, sender=User)
def user_pre_save(sender, instance, **kwargs):
    """
    Signal handler for pre-save User events.
    
    Actions:
    - Track password changes
    - Log role changes
    """
    if instance.pk:
        try:
            old_instance = User.objects.get(pk=instance.pk)
            
            # Check if password was changed
            if old_instance.password != instance.password:
                instance.last_password_change = timezone.now()
                
                # Log password change
                AuditLog.log_action(
                    action='PASSWORD_CHANGE',
                    resource_type='User',
                    resource_id=str(instance.id),
                    user=instance
                )
            
            # Check if role was changed
            if old_instance.role != instance.role:
                AuditLog.log_action(
                    action='ROLE_CHANGED',
                    resource_type='User',
                    resource_id=str(instance.id),
                    user=instance,
                    changes={
                        'old_role': old_instance.role,
                        'new_role': instance.role
                    }
                )
        except User.DoesNotExist:
            pass
