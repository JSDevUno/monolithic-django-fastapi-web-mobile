"""
Testing Settings

Settings for running the test suite.
Optimized for fast test execution.
"""
from .base import *  # noqa

# ============================================================================
# DEBUG MODE
# ============================================================================
DEBUG = True

# ============================================================================
# DATABASE - Use in-memory SQLite for faster tests
# ============================================================================
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': ':memory:',
    }
}

# Or use PostgreSQL test database (slower but more accurate)
if os.getenv('USE_POSTGRES_TESTS', 'False') == 'True':
    DATABASES = {
        'default': dj_database_url.config(
            default='postgresql://postgres:postgres@localhost:5432/test_django_fastapi_db',
            conn_max_age=0,
        )
    }

# ============================================================================
# PASSWORD HASHERS - Use faster hashing for tests
# ============================================================================
PASSWORD_HASHERS = [
    'django.contrib.auth.hashers.MD5PasswordHasher',
]

# ============================================================================
# CACHING - Use dummy cache for tests
# ============================================================================
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.dummy.DummyCache',
    }
}

# ============================================================================
# EMAIL - Use in-memory backend for tests
# ============================================================================
EMAIL_BACKEND = 'django.core.mail.backends.locmem.EmailBackend'

# ============================================================================
# CELERY - Run tasks synchronously in tests
# ============================================================================
CELERY_TASK_ALWAYS_EAGER = True
CELERY_TASK_EAGER_PROPAGATES = True
CELERY_BROKER_URL = 'memory://'
CELERY_RESULT_BACKEND = 'cache+memory://'

# ============================================================================
# MEDIA & STATIC - Use temporary directories
# ============================================================================
MEDIA_ROOT = '/tmp/test_media'
STATIC_ROOT = '/tmp/test_static'

# ============================================================================
# LOGGING - Reduce logging noise in tests
# ============================================================================
LOGGING['handlers']['console']['level'] = 'ERROR'
LOGGING['loggers']['django.db.backends']['level'] = 'ERROR'

# ============================================================================
# SECURITY - Disable for faster tests
# ============================================================================
SECURE_SSL_REDIRECT = False
SESSION_COOKIE_SECURE = False
CSRF_COOKIE_SECURE = False

# ============================================================================
# RATE LIMITING - Disable for tests
# ============================================================================
RATELIMIT_ENABLE = False

# ============================================================================
# MIGRATIONS - Use in-memory
# ============================================================================
# Speed up tests by keeping migrations in memory
class DisableMigrations:
    def __contains__(self, item):
        return True

    def __getitem__(self, item):
        return None

if os.getenv('DISABLE_MIGRATIONS', 'False') == 'True':
    MIGRATION_MODULES = DisableMigrations()

# ============================================================================
# THIRD-PARTY SERVICES - Disable external calls
# ============================================================================
ENABLE_FILE_VIRUS_SCAN = False
ENABLE_PASSWORD_BREACH_CHECK = False
