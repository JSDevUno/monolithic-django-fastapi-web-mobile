"""
Django URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
"""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include

# Customize admin URL for production security
admin_url = settings.ADMIN_URL if hasattr(settings, 'ADMIN_URL') else 'admin/'

urlpatterns = [
    # Django Admin
    path(f'{admin_url}', admin.site.urls),
    
    # Django REST Framework URLs
    path('api/v1/django/', include('apps.api.urls')),
    
    # Health Check Endpoints
    path('health/', include('apps.core.urls_health')),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    
    # Django Debug Toolbar
    if 'debug_toolbar' in settings.INSTALLED_APPS:
        import debug_toolbar
        urlpatterns = [
            path('__debug__/', include(debug_toolbar.urls)),
        ] + urlpatterns
