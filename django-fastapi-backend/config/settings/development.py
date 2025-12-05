"""
Development Settings

Settings for local development environment.
Extends base.py with development-specific configurations.
"""
from .base import *  # noqa

# ============================================================================
# DEBUG MODE
# ============================================================================
DEBUG = True

# ============================================================================
# ALLOWED HOSTS
# ============================================================================
ALLOWED_HOSTS = ['*']  # Allow all in development
INTERNAL_IPS = ['127.0.0.1', 'localhost']

# ============================================================================
# INSTALLED APPS (Development additions)
# ============================================================================
INSTALLED_APPS += [
    'django_extensions',  # ./manage.py shell_plus, etc.
]

# Add debug toolbar if not in Docker
if not os.getenv('DOCKER_CONTAINER'):
    INSTALLED_APPS += ['debug_toolbar']
    MIDDLEWARE.insert(0, 'debug_toolbar.middleware.DebugToolbarMiddleware')

# ============================================================================
# DATABASE
# ============================================================================
# Use base configuration, but with more verbose SQL logging if needed
if os.getenv('SQL_DEBUG', 'False') == 'True':
    LOGGING['loggers']['django.db.backends']['level'] = 'DEBUG'

# ============================================================================
# CACHING (More aggressive in production)
# ============================================================================
# You can disable caching in development for testing
if os.getenv('DISABLE_CACHE', 'False') == 'True':
    CACHES = {
        'default': {
            'BACKEND': 'django.core.cache.backends.dummy.DummyCache',
        }
    }

# ============================================================================
# EMAIL (Use console or Mailhog)
# ============================================================================
# Override to use console backend if not set
if not os.getenv('EMAIL_HOST'):
    EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'

# ============================================================================
# STATIC & MEDIA FILES
# ============================================================================
# Don't use ManifestStaticFilesStorage in development (no hashing)
STATICFILES_STORAGE = 'whitenoise.storage.CompressedStaticFilesStorage'

# ============================================================================
# CORS (More permissive in development)
# ============================================================================
CORS_ALLOW_ALL_ORIGINS = True
CORS_ALLOW_CREDENTIALS = True

# ============================================================================
# SECURITY (Disabled for development)
# ============================================================================
SECURE_SSL_REDIRECT = False
SECURE_HSTS_SECONDS = 0
SECURE_HSTS_INCLUDE_SUBDOMAINS = False
SECURE_HSTS_PRELOAD = False
SESSION_COOKIE_SECURE = False
CSRF_COOKIE_SECURE = False

# ============================================================================
# CELERY (Optional: Run tasks synchronously in development)
# ============================================================================
if os.getenv('CELERY_TASK_ALWAYS_EAGER', 'False') == 'True':
    CELERY_TASK_ALWAYS_EAGER = True
    CELERY_TASK_EAGER_PROPAGATES = True

# ============================================================================
# LOGGING (More verbose in development)
# ============================================================================
LOGGING['formatters']['colored'] = {
    '()': 'colorlog.ColoredFormatter',
    'format': '%(log_color)s%(levelname)-8s%(reset)s %(blue)s%(message)s',
}

LOGGING['handlers']['console']['formatter'] = 'verbose'

# ============================================================================
# DEVELOPMENT TOOLS
# ============================================================================
# Django Extensions
SHELL_PLUS_PRINT_SQL = True

# Django Debug Toolbar
DEBUG_TOOLBAR_CONFIG = {
    'SHOW_TOOLBAR_CALLBACK': lambda request: DEBUG,
}

# ============================================================================
# STORAGE (Use MinIO in development if USE_S3=True)
# ============================================================================
if os.getenv('USE_S3', 'False') == 'True':
    # MinIO or S3 configuration from base settings
    pass
