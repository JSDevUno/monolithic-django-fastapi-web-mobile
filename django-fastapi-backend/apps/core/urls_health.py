"""Health check URLs"""
from django.urls import path
from apps.core import health

urlpatterns = [
    path('', health.health_check, name='health_check'),
    path('db/', health.database_health, name='database_health'),
    path('redis/', health.redis_health, name='redis_health'),
]
