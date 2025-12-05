"""
User DRF Serializers
"""
from rest_framework import serializers
from django.contrib.auth import get_user_model

User = get_user_model()


class UserSerializer(serializers.ModelSerializer):
    """User serializer for safe public display."""
    
    class Meta:
        model = User
        fields = ['id', 'email', 'username', 'first_name', 'last_name', 
                 'role', 'is_verified', 'is_active', 'created_at']
        read_only_fields = ['id', 'email', 'role', 'is_verified', 'created_at']


class UserDetailSerializer(serializers.ModelSerializer):
    """Detailed user serializer with more fields."""
    
    full_name = serializers.CharField(source='get_full_name', read_only=True)
    
    class Meta:
        model = User
        fields = ['id', 'email', 'username', 'first_name', 'last_name', 
                 'full_name', 'phone', 'role', 'is_verified', 'is_active',
                 'preferences', 'created_at', 'last_login']
        read_only_fields = ['id', 'email', 'role', 'is_verified', 'created_at', 'last_login']


class UserUpdateSerializer(serializers.ModelSerializer):
    """Serializer for updating user profile."""
    
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'phone', 'preferences']
