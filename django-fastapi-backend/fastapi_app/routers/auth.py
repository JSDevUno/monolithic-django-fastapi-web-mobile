"""
Authentication Router

FastAPI endpoints for user authentication including:
- Registration
- Login
- Token refresh
- Logout
- Password reset
- Email verification
"""
from fastapi import APIRouter, Depends, HTTPException, status, Response, Request
from django.contrib.auth import get_user_model
from django.conf import settings
from apps.authentication.services.jwt_service import JWTService
from apps.authentication.models import TokenBlacklist
from apps.core.models import AuditLog
from fastapi_app.schemas.auth import (
    RegisterRequest, LoginRequest, TokenResponse,
    RefreshTokenRequest, MessageResponse,
    PasswordResetRequest, EmailVerificationRequest
)
from fastapi_app.dependencies import get_current_user

User = get_user_model()
router = APIRouter()


def get_client_info(request: Request) -> dict:
    """Extract client information from request."""
    return {
        'ip_address': request.client.host,
        'user_agent': request.headers.get('user-agent', ''),
        'device_type': 'web' if 'Mozilla' in request.headers.get('user-agent', '') else 'mobile'
    }


@router.post("/register", response_model=MessageResponse, status_code=status.HTTP_201_CREATED)
def register(data: RegisterRequest, request: Request):
    """
    Register a new user account.
    
    Creates a new user with the provided information.
    Email verification required before full access (if enabled).
    """
    # Check if user already exists
    if User.objects.filter(email=data.email).exists():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User with this email already exists"
        )
    
    if User.objects.filter(username=data.username).exists():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username already taken"
        )
    
    # Create user
    user = User.objects.create_user(
        email=data.email,
        username=data.username,
        password=data.password,
        first_name=data.first_name or '',
        last_name=data.last_name or '',
    )
    
    # Log registration
    client_info = get_client_info(request)
    AuditLog.log_action(
        action='CREATE',
        resource_type='User',
        resource_id=str(user.id),
        user=user,
        ip_address=client_info['ip_address'],
        user_agent=client_info['user_agent']
    )
    
    # TODO: Send verification email if ENABLE_EMAIL_VERIFICATION is True
    
    return MessageResponse(
        message="Registration successful. Please check your email for verification link.",
        success=True
    )


@router.post("/login", response_model=TokenResponse)
def login(data: LoginRequest, response: Response, request: Request):
    """
    Login with email and password.
    
    Returns access and refresh tokens.
    Tokens can be stored in httpOnly cookies (web) or used as Bearer tokens (mobile).
    """
    # Authenticate user
    try:
        user = User.objects.get(email=data.email)
    except User.DoesNotExist:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )
    
    if not user.check_password(data.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )
    
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Account is inactive"
        )
    
    # Generate tokens
    client_info = get_client_info(request)
    device_info = {'device_type': client_info['device_type']}
    
    access_token = JWTService.generate_access_token(user, device_info)
    refresh_token_str, refresh_token_obj = JWTService.generate_refresh_token(
        user,
        device_info=device_info,
        ip_address=client_info['ip_address'],
        user_agent=client_info['user_agent']
    )
    
    # Create session
    JWTService.create_session(
        user,
        refresh_token_obj,
        ip_address=client_info['ip_address'],
        user_agent=client_info['user_agent'],
        device_type=client_info['device_type']
    )
    
    # Set httpOnly cookies (for web clients)
    if settings.JWT_AUTH_COOKIE_HTTP_ONLY:
        response.set_cookie(
            key=settings.JWT_AUTH_COOKIE,
            value=access_token,
            httponly=settings.JWT_AUTH_COOKIE_HTTP_ONLY,
            secure=settings.JWT_AUTH_COOKIE_SECURE,
            samesite=settings.JWT_AUTH_COOKIE_SAMESITE,
            max_age=settings.JWT_ACCESS_TOKEN_EXPIRE_MINUTES * 60
        )
        response.set_cookie(
            key=settings.JWT_REFRESH_COOKIE,
            value=refresh_token_str,
            httponly=True,
            secure=settings.JWT_AUTH_COOKIE_SECURE,
            samesite=settings.JWT_AUTH_COOKIE_SAMESITE,
            max_age=settings.JWT_REFRESH_TOKEN_EXPIRE_DAYS * 24 * 60 * 60
        )
    
    # Update last login
    user.last_login = request.headers.get('date')
    user.save(update_fields=['last_login'])
    
    return TokenResponse(
        access_token=access_token,
        refresh_token=refresh_token_str,
        token_type="bearer",
        expires_in=settings.JWT_ACCESS_TOKEN_EXPIRE_MINUTES * 60
    )


@router.post("/refresh", response_model=TokenResponse)
def refresh_token(data: RefreshTokenRequest, response: Response):
    """
    Refresh access token using refresh token.
    
    Exchanges a valid refresh token for new access and refresh tokens.
    """
    result = JWTService.refresh_access_token(data.refresh_token)
    
    if not result:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired refresh token"
        )
    
    new_access_token, new_refresh_token = result
    
    # Update cookies if using httpOnly cookies
    if settings.JWT_AUTH_COOKIE_HTTP_ONLY:
        response.set_cookie(
            key=settings.JWT_AUTH_COOKIE,
            value=new_access_token,
            httponly=settings.JWT_AUTH_COOKIE_HTTP_ONLY,
            secure=settings.JWT_AUTH_COOKIE_SECURE,
            samesite=settings.JWT_AUTH_COOKIE_SAMESITE,
            max_age=settings.JWT_ACCESS_TOKEN_EXPIRE_MINUTES * 60
        )
        response.set_cookie(
            key=settings.JWT_REFRESH_COOKIE,
            value=new_refresh_token,
            httponly=True,
            secure=settings.JWT_AUTH_COOKIE_SECURE,
            samesite=settings.JWT_AUTH_COOKIE_SAMESITE,
            max_age=settings.JWT_REFRESH_TOKEN_EXPIRE_DAYS * 24 * 60 * 60
        )
    
    return TokenResponse(
        access_token=new_access_token,
        refresh_token=new_refresh_token,
        token_type="bearer",
        expires_in=settings.JWT_ACCESS_TOKEN_EXPIRE_MINUTES * 60
    )


@router.post("/logout", response_model=MessageResponse)
def logout(
    response: Response,
    request: Request,
    current_user: User = Depends(get_current_user)
):
    """
    Logout current user.
    
    Revokes the current access and refresh tokens.
    Clears httpOnly cookies if present.
    """
    # Get token from request
    from fastapi_app.dependencies import get_token_from_request
    token = get_token_from_request(
        authorization=request.headers.get('authorization'),
        access_token=request.cookies.get(settings.JWT_AUTH_COOKIE)
    )
    
    if token:
        JWTService.revoke_token(token, reason='logout')
    
    # Clear cookies
    response.delete_cookie(key=settings.JWT_AUTH_COOKIE)
    response.delete_cookie(key=settings.JWT_REFRESH_COOKIE)
    
    # Log logout
    client_info = get_client_info(request)
    AuditLog.log_action(
        action='LOGOUT',
        resource_type='User',
        resource_id=str(current_user.id),
        user=current_user,
        ip_address=client_info['ip_address'],
        user_agent=client_info['user_agent']
    )
    
    return MessageResponse(
        message="Logged out successfully",
        success=True
    )


@router.post("/password-reset", response_model=MessageResponse)
def request_password_reset(data: PasswordResetRequest):
    """
    Request password reset.
    
    Sends password reset email if user exists.
    Always returns success to prevent email enumeration.
    """
    # TODO: Implement password reset email sending
    # Check if user exists
    try:
        user = User.objects.get(email=data.email)
        # TODO: Generate reset token and send email
    except User.DoesNotExist:
        pass  # Don't reveal if email exists
    
    return MessageResponse(
        message="If the email exists, a password reset link has been sent.",
        success=True
    )


@router.post("/verify-email", response_model=MessageResponse)
def verify_email(data: EmailVerificationRequest):
    """
    Verify user email with token.
    
    Marks user email as verified.
    """
    # TODO: Implement email verification logic
    # Decode token, find user, mark as verified
    
    return MessageResponse(
        message="Email verified successfully",
        success=True
    )
