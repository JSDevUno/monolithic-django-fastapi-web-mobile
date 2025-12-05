"""
Core App Configuration

This app contains shared utilities, base models, and services used across the application.
"""
from django.apps import AppConfig


class CoreConfig(AppConfig):
    """Configuration for the core app."""
    
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.core'
    verbose_name = 'Core'
    
    def ready(self):
        """Import signals when app is ready."""
        # Import signals here if needed
        pass
