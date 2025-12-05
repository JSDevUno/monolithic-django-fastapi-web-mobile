"""
Users Router

FastAPI endpoints for user management including:
- Get current user profile
- Update user profile
- Get user by ID (admin only)
- List users (admin only)
- Manage user sessions
"""
from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File, Form
from django.contrib.auth import get_user_model
from django.core.files.storage import default_storage
from django.core.files.base import ContentFile
from django.utils import timezone
from asgiref.sync import sync_to_async
from typing import List
from apps.authentication.models import UserSession
from fastapi_app.schemas.users import (
    UserResponse, UserUpdate, UserSessionResponse
)
from fastapi_app.dependencies import (
    get_current_user, require_admin, require_staff
)
import uuid
import os

User = get_user_model()
router = APIRouter()


@router.get("/me", response_model=UserResponse)
def get_current_user_profile(current_user: User = Depends(get_current_user)):
    """
    Get current user profile.
    
    Returns the authenticated user's complete profile information.
    """
    # Convert UUID to string for Pydantic
    user_dict = {
        'id': str(current_user.id),
        'email': current_user.email,
        'username': current_user.username,
        'first_name': current_user.first_name,
        'last_name': current_user.last_name,
        'phone': current_user.phone,
        'role': current_user.role,
        'is_verified': current_user.is_verified,
        'is_active': current_user.is_active,
        'created_at': current_user.created_at,
        'last_login': current_user.last_login
    }
    return user_dict


@router.put("/me", response_model=UserResponse)
def update_current_user_profile(
    data: UserUpdate,
    current_user: User = Depends(get_current_user)
):
    """
    Update current user profile.
    
    Allows users to update their own profile information.
    """
    # Update user fields
    if data.first_name is not None:
        current_user.first_name = data.first_name
    if data.last_name is not None:
        current_user.last_name = data.last_name
    if data.phone is not None:
        current_user.phone = data.phone
    if data.preferences is not None:
        current_user.preferences = data.preferences
    
    current_user.save()
    
    return current_user


@router.get("/me/sessions", response_model=List[UserSessionResponse])
def get_user_sessions(current_user: User = Depends(get_current_user)):
    """
    Get current user's active sessions.
    
    Returns list of all active sessions for the authenticated user.
    """
    sessions = UserSession.objects.filter(
        user=current_user,
        is_active=True
    ).order_by('-last_activity')
    
    return list(sessions)


@router.delete("/me/sessions/{session_id}", status_code=status.HTTP_204_NO_CONTENT)
def revoke_user_session(
    session_id: str,
    current_user: User = Depends(get_current_user)
):
    """
    Revoke a specific user session.
    
    Terminates the specified session and revokes associated tokens.
    """
    try:
        session = UserSession.objects.get(
            id=session_id,
            user=current_user,
            is_active=True
        )
        session.terminate()
    except UserSession.DoesNotExist:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Session not found"
        )
    
    return None


@router.get("/{user_id}", response_model=UserResponse)
def get_user_by_id(
    user_id: str,
    admin_user: User = Depends(require_staff)
):
    """
    Get user by ID (staff only).
    
    Requires STAFF, ADMIN, or SUPER_ADMIN role.
    """
    try:
        user = User.objects.get(id=user_id)
        return user
    except User.DoesNotExist:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )


@router.get("/", response_model=List[UserResponse])
def list_users(
    skip: int = 0,
    limit: int = 20,
    admin_user: User = Depends(require_staff)
):
    """
    List users with pagination (staff only).
    
    Requires STAFF, ADMIN, or SUPER_ADMIN role.
    Returns paginated list of users.
    """
    users = User.objects.all().order_by('-created_at')[skip:skip + limit]
    return list(users)


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(
    user_id: str,
    admin_user: User = Depends(require_admin)
):
    """
    Soft delete user (admin only).
    
    Requires ADMIN or SUPER_ADMIN role.
    Performs soft delete (sets deleted_at timestamp).
    """
    try:
        user = User.objects.get(id=user_id)
        
        # Prevent self-deletion
        if user == admin_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Cannot delete your own account"
            )
        
        # Soft delete
        from django.utils import timezone
        user.deleted_at = timezone.now()
        user.is_active = False
        user.save()
        
    except User.DoesNotExist:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    return None


@router.post("/me/upload-id")
async def upload_id(
    id_type: str = Form(...),
    id_document: UploadFile = File(...),
    current_user: User = Depends(get_current_user)
):
    """
    Upload ID document for verification.
    """
    # Validate file type
    if not id_document.content_type.startswith('image/'):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only image files are allowed"
        )
    
    # Generate unique filename
    file_extension = os.path.splitext(id_document.filename)[1]
    now = timezone.now()
    filename = f"{current_user.id}_{uuid.uuid4()}{file_extension}"
    file_path = f"id_documents/{now.year}/{now.month:02d}/{filename}"
    
    # Save file
    content = await id_document.read()
    
    # Use sync_to_async for Django ORM operations
    @sync_to_async
    def save_file_and_update_user():
        saved_path = default_storage.save(file_path, ContentFile(content))
        current_user.id_document = saved_path
        current_user.id_document_type = id_type
        current_user.id_verification_status = 'pending'
        current_user.id_submitted_at = timezone.now()
        current_user.save()
        return saved_path
    
    saved_path = await save_file_and_update_user()
    
    return {
        "message": "ID uploaded successfully", 
        "status": "pending",
        "file_path": saved_path
    }


@router.get("/me/verification-status")
async def get_verification_status(
    current_user: User = Depends(get_current_user)
):
    """
    Get ID verification status.
    """
    @sync_to_async
    def get_status():
        return {
            "status": current_user.id_verification_status,
            "document_type": current_user.id_document_type,
            "submitted_at": current_user.id_submitted_at.isoformat() if current_user.id_submitted_at else None,
            "reviewed_at": current_user.id_reviewed_at.isoformat() if current_user.id_reviewed_at else None,
            "rejection_reason": current_user.id_rejection_reason,
            "has_document": bool(current_user.id_document)
        }
    
    return await get_status()
