"""
FastAPI Dependencies

Dependency injection for authentication, authorization, and database access.
"""
from typing import Optional
from fastapi import Depends, HTTPException, status, Cookie, Header
from django.contrib.auth import get_user_model
from apps.authentication.services.jwt_service import JWTService

User = get_user_model()


def get_token_from_request(
    authorization: Optional[str] = Header(None),
    access_token: Optional[str] = Cookie(None)
) -> Optional[str]:
    """
    Extract JWT token from Authorization header or cookie.
    
    Args:
        authorization: Authorization header value
        access_token: Access token from cookie
        
    Returns:
        Token string or None
    """
    # Try Authorization header first (mobile)
    if authorization and authorization.startswith('Bearer '):
        return authorization[7:]
    
    # Try cookie (web)
    if access_token:
        return access_token
    
    return None


def get_current_user(
    token: Optional[str] = Depends(get_token_from_request)
) -> User:
    """
    Get current authenticated user from JWT token.
    
    Args:
        token: JWT token from request
        
    Returns:
        User instance
        
    Raises:
        HTTPException: If token is missing or invalid
    """
    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    user = JWTService.get_user_from_token(token)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User account is inactive"
        )
    
    return user


def get_current_active_user(
    current_user: User = Depends(get_current_user)
) -> User:
    """
    Get current active user.
    
    Args:
        current_user: User from get_current_user
        
    Returns:
        Active user instance
        
    Raises:
        HTTPException: If user is inactive
    """
    if not current_user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Inactive user"
        )
    return current_user


def get_current_verified_user(
    current_user: User = Depends(get_current_user)
) -> User:
    """
    Get current verified user.
    
    Args:
        current_user: User from get_current_user
        
    Returns:
        Verified user instance
        
    Raises:
        HTTPException: If user email is not verified
    """
    if not current_user.is_verified:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Email not verified"
        )
    return current_user


def require_role(allowed_roles: list):
    """
    Dependency to require specific user roles.
    
    Args:
        allowed_roles: List of allowed role names
        
    Returns:
        Dependency function
        
    Example:
        @router.get("/admin")
        async def admin_only(user: User = Depends(require_role(['ADMIN', 'SUPER_ADMIN']))):
            pass
    """
    def check_role(current_user: User = Depends(get_current_user)) -> User:
        if current_user.role not in allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Requires one of these roles: {', '.join(allowed_roles)}"
            )
        return current_user
    
    return check_role


# Convenience dependencies for common roles
def require_admin(current_user: User = Depends(require_role(['SUPER_ADMIN', 'ADMIN']))):
    """Require ADMIN or SUPER_ADMIN role."""
    return current_user


def require_staff(current_user: User = Depends(require_role(['SUPER_ADMIN', 'ADMIN', 'STAFF']))):
    """Require STAFF, ADMIN, or SUPER_ADMIN role."""
    return current_user
