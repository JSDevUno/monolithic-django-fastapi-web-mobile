"""
Health Check Views

Simple health check endpoints for monitoring.
"""
from django.http import JsonResponse
from django.db import connection
from django.core.cache import cache
import redis


def health_check(request):
    """Overall health check."""
    return JsonResponse({
        'status': 'healthy',
        'service': 'Django FastAPI Backend'
    })


def database_health(request):
    """Database connectivity health check."""
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
        return JsonResponse({'status': 'healthy', 'database': 'ok'})
    except Exception as e:
        return JsonResponse({'status': 'unhealthy', 'database': str(e)}, status=503)


def redis_health(request):
    """Redis connectivity health check."""
    try:
        cache.set('health_check', 'ok', 10)
        value = cache.get('health_check')
        if value == 'ok':
            return JsonResponse({'status': 'healthy', 'redis': 'ok'})
        return JsonResponse({'status': 'unhealthy', 'redis': 'failed to retrieve value'}, status=503)
    except Exception as e:
        return JsonResponse({'status': 'unhealthy', 'redis': str(e)}, status=503)
