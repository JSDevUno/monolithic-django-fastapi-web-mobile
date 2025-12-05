"""
Pytest Configuration and Fixtures

Shared fixtures and configuration for all tests.
"""
import pytest
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient
from fastapi.testclient import TestClient
from fastapi_app.main import app as fastapi_app

User = get_user_model()


# ============================================================================
# Django/DRF Fixtures
# ============================================================================

@pytest.fixture
def api_client():
    """Django REST Framework API client."""
    return APIClient()


@pytest.fixture
def user(db):
    """Create a regular user."""
    return User.objects.create_user(
        email='user@example.com',
        username='testuser',
        password='testpass123',
        is_verified=True
    )


@pytest.fixture
def admin_user(db):
    """Create an admin user."""
    return User.objects.create_user(
        email='admin@example.com',
        username='admin',
        password='adminpass123',
        role=User.ADMIN,
        is_verified=True
    )


@pytest.fixture
def superuser(db):
    """Create a superuser."""
    return User.objects.create_superuser(
        email='super@example.com',
        username='superadmin',
        password='superpass123'
    )


# ============================================================================
# FastAPI Fixtures
# ============================================================================

@pytest.fixture
def fastapi_client():
    """FastAPI test client."""
    return TestClient(fastapi_app)


@pytest.fixture
def auth_headers(user):
    """Get authentication headers for a user."""
    from apps.authentication.services.jwt_service import JWTService
    token = JWTService.generate_access_token(user)
    return {'Authorization': f'Bearer {token}'}


@pytest.fixture
def admin_auth_headers(admin_user):
    """Get authentication headers for admin user."""
    from apps.authentication.services.jwt_service import JWTService
    token = JWTService.generate_access_token(admin_user)
    return {'Authorization': f'Bearer {token}'}


# ============================================================================
# Database Fixtures
# ============================================================================

@pytest.fixture(scope='function')
def django_db_setup(django_db_setup, django_db_blocker):
    """Custom database setup for tests."""
    with django_db_blocker.unblock():
        # Any custom database setup can go here
        pass


# ============================================================================
# Cleanup Fixtures
# ============================================================================

@pytest.fixture(autouse=True)
def cleanup(db):
    """Clean up after each test."""
    yield
    # Cleanup code if needed


# ============================================================================
# Pytest Configuration
# ============================================================================

def pytest_configure(config):
    """Pytest configuration hook."""
    # Set up any additional configuration here
    pass
