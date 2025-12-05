"""
Authentication Tests

Tests for JWT authentication, login, registration, and token management.
"""
import pytest
from django.contrib.auth import get_user_model
from apps.authentication.services.jwt_service import JWTService
from apps.authentication.models import RefreshToken, TokenBlacklist

User = get_user_model()


@pytest.mark.django_db
class TestJWTService:
    """Test JWT service functionality."""
    
    def test_generate_access_token(self, user):
        """Test access token generation."""
        token = JWTService.generate_access_token(user)
        assert token is not None
        assert isinstance(token, str)
    
    def test_generate_refresh_token(self, user):
        """Test refresh token generation."""
        token_str, token_obj = JWTService.generate_refresh_token(user)
        assert token_str is not None
        assert isinstance(token_obj, RefreshToken)
        assert token_obj.user == user
    
    def test_verify_access_token(self, user):
        """Test access token verification."""
        token = JWTService.generate_access_token(user)
        payload = JWTService.verify_token(token, 'access')
        assert payload is not None
        assert payload['user_id'] == str(user.id)
        assert payload['email'] == user.email
    
    def test_refresh_access_token(self, user):
        """Test token refresh."""
        refresh_token_str, _ = JWTService.generate_refresh_token(user)
        result = JWTService.refresh_access_token(refresh_token_str)
        assert result is not None
        new_access_token, new_refresh_token = result
        assert new_access_token is not None
        assert new_refresh_token is not None
    
    def test_revoke_token(self, user):
        """Test token revocation."""
        token = JWTService.generate_access_token(user)
        JWTService.revoke_token(token)
        assert TokenBlacklist.is_blacklisted(token)
    
    def test_get_user_from_token(self, user):
        """Test getting user from token."""
        token = JWTService.generate_access_token(user)
        retrieved_user = JWTService.get_user_from_token(token)
        assert retrieved_user == user


@pytest.mark.django_db
class TestAuthentication:
    """Test authentication endpoints."""
    
    def test_register(self, fastapi_client):
        """Test user registration."""
        response = fastapi_client.post(
            '/api/v1/auth/register',
            json={
                'email': 'newuser@example.com',
                'username': 'newuser',
                'password': 'StrongPass123!',
                'password_confirm': 'StrongPass123!'
            }
        )
        assert response.status_code == 201
        assert 'message' in response.json()
    
    def test_login(self, fastapi_client, user):
        """Test user login."""
        response = fastapi_client.post(
            '/api/v1/auth/login',
            json={
                'email': user.email,
                'password': 'testpass123'
            }
        )
        assert response.status_code == 200
        data = response.json()
        assert 'access_token' in data
        assert 'refresh_token' in data
    
    def test_logout(self, fastapi_client, user, auth_headers):
        """Test user logout."""
        response = fastapi_client.post(
            '/api/v1/auth/logout',
            headers=auth_headers
        )
        assert response.status_code == 200
    
    def test_get_current_user(self, fastapi_client, user, auth_headers):
        """Test getting current user."""
        response = fastapi_client.get(
            '/api/v1/users/me',
            headers=auth_headers
        )
        assert response.status_code == 200
        data = response.json()
        assert data['email'] == user.email
