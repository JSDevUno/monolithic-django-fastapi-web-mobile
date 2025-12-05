"""
User Tests

Tests for user model, permissions, and endpoints.
"""
import pytest
from django.contrib.auth import get_user_model

User = get_user_model()


@pytest.mark.django_db
class TestUserModel:
    """Test User model functionality."""
    
    def test_create_user(self):
        """Test creating a regular user."""
        user = User.objects.create_user(
            email='test@example.com',
            username='testuser',
            password='testpass123'
        )
        assert user.email == 'test@example.com'
        assert user.role == User.USER
        assert user.check_password('testpass123')
    
    def test_create_superuser(self):
        """Test creating a superuser."""
        user = User.objects.create_superuser(
            email='admin@example.com',
            username='admin',
            password='adminpass123'
        )
        assert user.is_superuser
        assert user.is_staff
        assert user.role == User.SUPER_ADMIN
    
    def test_user_roles(self, user):
        """Test user role methods."""
        user.role = User.ADMIN
        user.save()
        assert user.is_admin
        assert user.has_role(User.ADMIN)
        assert user.can_manage_users()
    
    def test_get_full_name(self, user):
        """Test get_full_name method."""
        user.first_name = 'John'
        user.last_name = 'Doe'
        user.save()
        assert user.get_full_name() == 'John Doe'


@pytest.mark.django_db
class TestUserEndpoints:
    """Test user API endpoints."""
    
    def test_get_user_list_as_admin(self, fastapi_client, admin_user, admin_auth_headers):
        """Test listing users as admin."""
        response = fastapi_client.get(
            '/api/v1/users/',
            headers=admin_auth_headers
        )
        assert response.status_code == 200
        assert isinstance(response.json(), list)
    
    def test_get_user_list_as_user_fails(self, fastapi_client, user, auth_headers):
        """Test that regular users cannot list all users."""
        response = fastapi_client.get(
            '/api/v1/users/',
            headers=auth_headers
        )
        assert response.status_code == 403
    
    def test_update_own_profile(self, fastapi_client, user, auth_headers):
        """Test updating own profile."""
        response = fastapi_client.put(
            '/api/v1/users/me',
            headers=auth_headers,
            json={
                'first_name': 'Updated',
                'last_name': 'Name'
            }
        )
        assert response.status_code == 200
        data = response.json()
        assert data['first_name'] == 'Updated'
    
    def test_get_user_sessions(self, fastapi_client, user, auth_headers):
        """Test getting user sessions."""
        response = fastapi_client.get(
            '/api/v1/users/me/sessions',
            headers=auth_headers
        )
        assert response.status_code == 200
        assert isinstance(response.json(), list)
