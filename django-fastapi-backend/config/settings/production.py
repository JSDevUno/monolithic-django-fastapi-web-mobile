"""
Production Settings

Settings for production deployment.
Extends base.py with production-specific configurations including security hardening.
"""
from .base import *  # noqa

# ============================================================================
# DEBUG MODE (Must be False in production)
# ============================================================================
DEBUG = False

# ============================================================================
# SECURITY - HTTPS/SSL
# ============================================================================
SECURE_SSL_REDIRECT = True
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')

# HSTS (HTTP Strict Transport Security)
SECURE_HSTS_SECONDS = 31536000  # 1 year
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True

# ============================================================================
# SECURITY - COOKIES
# ============================================================================
SESSION_COOKIE_SECURE = True
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SAMESITE = 'Lax'

CSRF_COOKIE_SECURE = True
CSRF_COOKIE_HTTPONLY = True
CSRF_COOKIE_SAMESITE = 'Lax'

# ============================================================================
# SECURITY - CONTENT SECURITY
# ============================================================================
X_FRAME_OPTIONS = 'DENY'
SECURE_CONTENT_TYPE_NOSNIFF = True
SECURE_BROWSER_XSS_FILTER = True

# Content Security Policy (Optional - customize as needed)
# CSP_DEFAULT_SRC = ("'self'",)
# CSP_SCRIPT_SRC = ("'self'", "'unsafe-inline'", "https://cdn.example.com")
# CSP_STYLE_SRC = ("'self'", "'unsafe-inline'")
# CSP_IMG_SRC = ("'self'", "data:", "https:")
# CSP_FONT_SRC = ("'self'", "data:")

# ============================================================================
# DATABASE - Production Optimizations
# ============================================================================
# Connection pooling is handled by dj-database-url in base.py
# Consider using pgBouncer for very high traffic

DATABASES['default']['CONN_MAX_AGE'] = 600  # 10 minutes
DATABASES['default']['OPTIONS'] = {
    'sslmode': 'require',  # Require SSL for database connections
    'connect_timeout': 10,
}

# ============================================================================
# STATIC FILES - Use S3/CloudFront in Production
# ============================================================================
if os.getenv('USE_S3', 'False') == 'True':
    # AWS S3 Settings
    AWS_STORAGE_BUCKET_NAME = os.getenv('AWS_STORAGE_BUCKET_NAME')
    AWS_S3_REGION_NAME = os.getenv('AWS_S3_REGION_NAME', 'us-east-1')
    AWS_S3_CUSTOM_DOMAIN = os.getenv('AWS_S3_CUSTOM_DOMAIN', '')
    AWS_S3_OBJECT_PARAMETERS = {
        'CacheControl': 'max-age=86400',  # 1 day
    }
    AWS_DEFAULT_ACL = 'private'
    AWS_S3_FILE_OVERWRITE = False
    AWS_QUERYSTRING_AUTH = True
    
    # Static files configuration
    STATICFILES_STORAGE = 'storages.backends.s3boto3.S3Boto3Storage'
    DEFAULT_FILE_STORAGE = 'apps.core.storage.MediaStorage'
    
    # Media files URL
    if AWS_S3_CUSTOM_DOMAIN:
        STATIC_URL = f'https://{AWS_S3_CUSTOM_DOMAIN}/static/'
        MEDIA_URL = f'https://{AWS_S3_CUSTOM_DOMAIN}/media/'
    else:
        STATIC_URL = f'https://{AWS_STORAGE_BUCKET_NAME}.s3.{AWS_S3_REGION_NAME}.amazonaws.com/static/'
        MEDIA_URL = f'https://{AWS_STORAGE_BUCKET_NAME}.s3.{AWS_S3_REGION_NAME}.amazonaws.com/media/'
else:
    # Use WhiteNoise for static files if not using S3
    STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'

# ============================================================================
# EMAIL - Production SMTP
# ============================================================================
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
# Or use AWS SES:
# EMAIL_BACKEND = 'django_ses.SESBackend'

# ============================================================================
# LOGGING - Production Logging
# ============================================================================
LOGGING['handlers']['file'] = {
    'level': 'WARNING',
    'class': 'logging.handlers.RotatingFileHandler',
    'filename': os.getenv('LOG_FILE_PATH', '/var/log/django/django.log'),
    'maxBytes': int(os.getenv('LOG_FILE_MAX_BYTES', 10485760)),  # 10MB
    'backupCount': int(os.getenv('LOG_FILE_BACKUP_COUNT', 10)),
    'formatter': 'json',
}

LOGGING['handlers']['error_file'] = {
    'level': 'ERROR',
    'class': 'logging.handlers.RotatingFileHandler',
    'filename': os.getenv('ERROR_LOG_FILE_PATH', '/var/log/django/error.log'),
    'maxBytes': int(os.getenv('LOG_FILE_MAX_BYTES', 10485760)),
    'backupCount': 5,
    'formatter': 'json',
}

LOGGING['root']['handlers'] = ['console', 'file', 'error_file']
LOGGING['loggers']['django']['handlers'] = ['console', 'file', 'error_file']

# ============================================================================
# SENTRY - Error Tracking
# ============================================================================
SENTRY_DSN = os.getenv('SENTRY_DSN', '')
if SENTRY_DSN:
    import sentry_sdk
    from sentry_sdk.integrations.django import DjangoIntegration
    from sentry_sdk.integrations.celery import CeleryIntegration
    from sentry_sdk.integrations.redis import RedisIntegration
    
    sentry_sdk.init(
        dsn=SENTRY_DSN,
        integrations=[
            DjangoIntegration(),
            CeleryIntegration(),
            RedisIntegration(),
        ],
        environment=os.getenv('SENTRY_ENVIRONMENT', 'production'),
        traces_sample_rate=float(os.getenv('SENTRY_TRACES_SAMPLE_RATE', 0.1)),
        send_default_pii=False,  # Don't send personally identifiable information
        attach_stacktrace=True,
        request_bodies='medium',
    )

# ============================================================================
# CACHING - Production Redis Configuration
# ============================================================================
# Redis connection pooling
CACHES['default']['OPTIONS']['CONNECTION_POOL_KWARGS'] = {
    'max_connections': 100,
    'retry_on_timeout': True,
}

# ============================================================================
# CELERY - Production Configuration
# ============================================================================
CELERY_TASK_ALWAYS_EAGER = False
CELERY_BROKER_POOL_LIMIT = 10
CELERY_WORKER_PREFETCH_MULTIPLIER = 4
CELERY_WORKER_MAX_TASKS_PER_CHILD = 1000

# ============================================================================
# CORS - Production (Strict)
# ============================================================================
CORS_ALLOW_ALL_ORIGINS = False
# CORS_ALLOWED_ORIGINS is set in base.py from environment variable

# ============================================================================
# RATE LIMITING - Production (Stricter)
# ============================================================================
RATELIMIT_ENABLE = True

# ============================================================================
# HEALTH CHECKS
# ============================================================================
if os.getenv('HEALTH_CHECK_ENABLED', 'True') == 'True':
    INSTALLED_APPS += ['health_check', 'health_check.db', 'health_check.cache', 'health_check.storage']

# ============================================================================
# PROMETHEUS METRICS (Optional)
# ============================================================================
if os.getenv('ENABLE_PROMETHEUS_METRICS', 'False') == 'True':
    INSTALLED_APPS += ['django_prometheus']
    MIDDLEWARE.insert(0, 'django_prometheus.middleware.PrometheusBeforeMiddleware')
    MIDDLEWARE.append('django_prometheus.middleware.PrometheusAfterMiddleware')

# ============================================================================
# ADMIN - Production Security
# ============================================================================
# Change admin URL in production for security
ADMIN_URL = os.getenv('ADMIN_URL', 'admin/')

# ============================================================================
# TEMPLATES - Production Optimizations
# ============================================================================
TEMPLATES[0]['OPTIONS']['loaders'] = [
    (
        'django.template.loaders.cached.Loader',
        [
            'django.template.loaders.filesystem.Loader',
            'django.template.loaders.app_directories.Loader',
        ],
    ),
]

# ============================================================================
# PASSWORD VALIDATION - Stricter in Production
# ============================================================================
AUTH_PASSWORD_VALIDATORS += [
    {
        'NAME': 'apps.core.validators.PasswordBreachValidator',
        'OPTIONS': {'enabled': ENABLE_PASSWORD_BREACH_CHECK},
    },
]
