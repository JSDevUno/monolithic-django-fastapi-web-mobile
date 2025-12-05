"""
Custom Exception Handlers

Centralized exception handling for both Django REST Framework and FastAPI.
"""
from rest_framework.views import exception_handler as drf_exception_handler
from rest_framework.response import Response
from rest_framework import status
from django.core.exceptions import ValidationError as DjangoValidationError
from django.http import Http404


def custom_exception_handler(exc, context):
    """
    Custom exception handler for Django REST Framework.
    
    Provides consistent error response format across the API.
    """
    # Call DRF's default exception handler first
    response = drf_exception_handler(exc, context)
    
    if response is not None:
        # Customize the response data
        custom_response_data = {
            'error': True,
            'message': str(exc),
            'details': response.data,
            'status_code': response.status_code
        }
        response.data = custom_response_data
        return response
    
    # Handle Django's built-in exceptions
    if isinstance(exc, DjangoValidationError):
        return Response({
            'error': True,
            'message': 'Validation error',
            'details': exc.message_dict if hasattr(exc, 'message_dict') else {'error': exc.messages},
            'status_code': status.HTTP_400_BAD_REQUEST
        }, status=status.HTTP_400_BAD_REQUEST)
    
    if isinstance(exc, Http404):
        return Response({
            'error': True,
            'message': 'Not found',
            'details': {'error': str(exc)},
            'status_code': status.HTTP_404_NOT_FOUND
        }, status=status.HTTP_404_NOT_FOUND)
    
    # Handle unexpected exceptions
    return Response({
        'error': True,
        'message': 'Internal server error',
        'details': {'error': str(exc)},
        'status_code': status.HTTP_500_INTERNAL_SERVER_ERROR
    }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
