"""
ASGI Configuration for Django + FastAPI Integration

This module combines Django's ASGI application with FAPIast to create a hybrid backend.
Django handles the admin panel and traditional CRUD operations, while FastAPI provides
high-performance modern API endpoints.

The integration allows both frameworks to coexist, with requests routed based on path:
- /api/v1/* -> FastAPI (high-performance endpoints)
- /admin/* -> Django Admin
- /api/v1/django/* -> Django REST Framework

For more information on ASGI, see:
https://docs.djangoproject.com/en/5.1/howto/deployment/asgi/
"""
import os
import sys
from pathlib import Path

# Add project root to Python path
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

# Load environment variables
try:
    from dotenv import load_dotenv
    env_file = BASE_DIR / '.env'
    if env_file.exists():
        load_dotenv(env_file)
except ImportError:
    pass

# Set Django settings module
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings.development')

# Import Django ASGI application
import django
django.setup()

from django.core.asgi import get_asgi_application

# Import FastAPI app
from fastapi_app.main import app as fastapi_app
from fastapi import Request, Response
from fastapi.middleware.cors import CORSMiddleware

# Get Django ASGI application
django_asgi_app = get_asgi_application()


# ============================================================================
# ASGI Application with Django + FastAPI Integration
# ============================================================================

async def application(scope, receive, send):
    """
    Main ASGI application that routes requests between Django and FastAPI.
    
    Routing logic:
    - Paths starting with /api/v1/ -> FastAPI
    - /docs, /redoc, /openapi.json -> FastAPI (Swagger docs)
    - All other paths -> Django
    
    Args:
        scope: ASGI connection scope
        receive: ASGI receive channel
        send: ASGI send channel
    """
    if scope['type'] == 'http':
        path = scope['path']
        
        # Route FastAPI endpoints and documentation
        if (path.startswith('/api/v1/') and not path.startswith('/api/v1/django/')) or \
           path in ['/docs', '/redoc', '/openapi.json'] or \
           path.startswith('/docs') or path.startswith('/redoc'):
            await fastapi_app(scope, receive, send)
        # Route to Django for everything else
        else:
            await django_asgi_app(scope, receive, send)
            
    elif scope['type'] == 'websocket':
        # WebSocket connections -> FastAPI
        if scope['path'].startswith('/ws/'):
            await fastapi_app(scope, receive, send)
        else:
            await django_asgi_app(scope, receive, send)
            
    elif scope['type'] == 'lifespan':
        # Handle lifespan events for both apps
        await fastapi_app(scope, receive, send)
    else:
        # Default to Django for other protocol types
        await django_asgi_app(scope, receive, send)


# ============================================================================
# Production ASGI Application (for Uvicorn/Gunicorn)
# ============================================================================
app = application


# ============================================================================
# Alternative: Mount FastAPI under Django (if preferred)
# ============================================================================
# from fastapi.middleware.wsgi import WSGIMiddleware
#
# fastapi_app.mount("/django", WSGIMiddleware(django_asgi_app))
# app = fastapi_app
