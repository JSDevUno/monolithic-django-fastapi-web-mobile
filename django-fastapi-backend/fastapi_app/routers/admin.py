"""
Admin Router

FastAPI endpoints for admin functionality:
- User management
- Analytics
- System statistics
"""
from fastapi import APIRouter, Depends, HTTPException, status, Query
from django.contrib.auth import get_user_model
from django.db.models import Count, Q
from django.utils import timezone
from asgiref.sync import sync_to_async
from datetime import datetime, timedelta
from typing import List, Optional
from fastapi_app.dependencies import require_staff
from pydantic import BaseModel, EmailStr

User = get_user_model()
router = APIRouter()


# Schemas
class UserResponse(BaseModel):
    id: str
    email: str
    username: str
    first_name: str
    last_name: str
    role: str
    is_active: bool
    is_verified: bool
    is_staff: bool
    created_at: str
    last_login: Optional[str] = None

    class Config:
        from_attributes = True


class UserUpdate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    role: Optional[str] = None
    is_active: Optional[bool] = None
    is_staff: Optional[bool] = None


class StatsResponse(BaseModel):
    total_users: int
    active_users: int
    new_users_today: int
    new_users_this_week: int
    new_users_this_month: int


class AnalyticsResponse(BaseModel):
    user_registrations: List[dict]
    user_roles: List[dict]
    active_vs_inactive: dict


# Endpoints
@router.get("/users", response_model=List[UserResponse])
def list_users(
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    search: Optional[str] = None,
    role: Optional[str] = None,
    is_active: Optional[bool] = None,
    current_user: User = Depends(require_staff)
):
    """
    List all users with pagination and filters.
    Requires staff privileges.
    """
    queryset = User.objects.all()
    
    # Apply filters
    if search:
        queryset = queryset.filter(
            Q(email__icontains=search) |
            Q(username__icontains=search) |
            Q(first_name__icontains=search) |
            Q(last_name__icontains=search)
        )
    
    if role:
        queryset = queryset.filter(role=role)
    
    if is_active is not None:
        queryset = queryset.filter(is_active=is_active)
    
    # Order by creation date (newest first)
    queryset = queryset.order_by('-created_at')
    
    # Pagination
    users = list(queryset[skip:skip + limit])
    
    return [
        UserResponse(
            id=str(user.id),
            email=user.email,
            username=user.username,
            first_name=user.first_name or '',
            last_name=user.last_name or '',
            role=user.role,
            is_active=user.is_active,
            is_verified=user.is_verified,
            is_staff=user.is_staff,
            created_at=user.created_at.isoformat(),
            last_login=user.last_login.isoformat() if user.last_login else None
        )
        for user in users
    ]


@router.get("/users/{user_id}", response_model=UserResponse)
def get_user(
    user_id: str,
    current_user: User = Depends(require_staff)
):
    """Get user by ID. Requires staff privileges."""
    try:
        user = User.objects.get(id=user_id)
    except User.DoesNotExist:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    return UserResponse(
        id=str(user.id),
        email=user.email,
        username=user.username,
        first_name=user.first_name or '',
        last_name=user.last_name or '',
        role=user.role,
        is_active=user.is_active,
        is_verified=user.is_verified,
        is_staff=user.is_staff,
        created_at=user.created_at.isoformat(),
        last_login=user.last_login.isoformat() if user.last_login else None
    )


@router.put("/users/{user_id}", response_model=UserResponse)
def update_user(
    user_id: str,
    data: UserUpdate,
    current_user: User = Depends(require_staff)
):
    """Update user. Requires staff privileges."""
    try:
        user = User.objects.get(id=user_id)
    except User.DoesNotExist:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    # Update fields
    if data.first_name is not None:
        user.first_name = data.first_name
    if data.last_name is not None:
        user.last_name = data.last_name
    if data.role is not None:
        user.role = data.role
    if data.is_active is not None:
        user.is_active = data.is_active
    if data.is_staff is not None:
        user.is_staff = data.is_staff
    
    user.save()
    
    return UserResponse(
        id=str(user.id),
        email=user.email,
        username=user.username,
        first_name=user.first_name or '',
        last_name=user.last_name or '',
        role=user.role,
        is_active=user.is_active,
        is_verified=user.is_verified,
        is_staff=user.is_staff,
        created_at=user.created_at.isoformat(),
        last_login=user.last_login.isoformat() if user.last_login else None
    )


@router.delete("/users/{user_id}")
def delete_user(
    user_id: str,
    current_user: User = Depends(require_staff)
):
    """Delete user. Requires staff privileges."""
    try:
        user = User.objects.get(id=user_id)
    except User.DoesNotExist:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    # Prevent deleting yourself
    if str(user.id) == str(current_user.id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot delete your own account"
        )
    
    user.delete()
    
    return {"message": "User deleted successfully"}


@router.get("/stats", response_model=StatsResponse)
def get_stats(current_user: User = Depends(require_staff)):
    """Get system statistics. Requires staff privileges."""
    now = datetime.now()
    today_start = now.replace(hour=0, minute=0, second=0, microsecond=0)
    week_start = today_start - timedelta(days=7)
    month_start = today_start - timedelta(days=30)
    
    total_users = User.objects.count()
    active_users = User.objects.filter(is_active=True).count()
    new_users_today = User.objects.filter(created_at__gte=today_start).count()
    new_users_this_week = User.objects.filter(created_at__gte=week_start).count()
    new_users_this_month = User.objects.filter(created_at__gte=month_start).count()
    
    return StatsResponse(
        total_users=total_users,
        active_users=active_users,
        new_users_today=new_users_today,
        new_users_this_week=new_users_this_week,
        new_users_this_month=new_users_this_month
    )


@router.get("/analytics", response_model=AnalyticsResponse)
def get_analytics(current_user: User = Depends(require_staff)):
    """Get analytics data. Requires staff privileges."""
    # User registrations over last 30 days
    now = datetime.now()
    registrations = []
    for i in range(30, -1, -1):
        date = now - timedelta(days=i)
        date_start = date.replace(hour=0, minute=0, second=0, microsecond=0)
        date_end = date_start + timedelta(days=1)
        count = User.objects.filter(
            created_at__gte=date_start,
            created_at__lt=date_end
        ).count()
        registrations.append({
            'date': date_start.strftime('%Y-%m-%d'),
            'count': count
        })
    
    # User roles distribution
    roles = User.objects.values('role').annotate(count=Count('role'))
    user_roles = [{'role': r['role'], 'count': r['count']} for r in roles]
    
    # Active vs inactive users
    active_count = User.objects.filter(is_active=True).count()
    inactive_count = User.objects.filter(is_active=False).count()
    active_vs_inactive = {
        'active': active_count,
        'inactive': inactive_count
    }
    
    return AnalyticsResponse(
        user_registrations=registrations,
        user_roles=user_roles,
        active_vs_inactive=active_vs_inactive
    )


@router.get("/pending-verifications")
async def get_pending_verifications(
    current_user: User = Depends(require_staff)
):
    """
    Get all users with pending ID verification.
    Requires staff privileges.
    """
    @sync_to_async
    def get_pending():
        users = User.objects.filter(id_verification_status='pending')
        return [
            {
                "id": str(user.id),
                "email": user.email,
                "username": user.username,
                "first_name": user.first_name or '',
                "last_name": user.last_name or '',
                "id_document": user.id_document.url if user.id_document else None,
                "id_document_type": user.id_document_type,
                "submitted_at": user.id_submitted_at.isoformat() if user.id_submitted_at else None
            }
            for user in users
        ]
    
    return await get_pending()


@router.post("/verify-id/{user_id}")
async def verify_id(
    user_id: str,
    action: str,  # 'approve' or 'reject'
    reason: Optional[str] = None,
    current_user: User = Depends(require_staff)
):
    """
    Approve or reject user ID verification.
    Requires staff privileges.
    """
    @sync_to_async
    def verify_user():
        try:
            user = User.objects.get(id=user_id)
        except User.DoesNotExist:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        
        if action == 'approve':
            user.id_verification_status = 'approved'
            user.is_verified = True
            message = "ID approved successfully"
        elif action == 'reject':
            user.id_verification_status = 'rejected'
            user.id_rejection_reason = reason or 'ID verification failed'
            message = "ID rejected successfully"
        else:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Action must be 'approve' or 'reject'"
            )
        
        user.id_reviewed_at = timezone.now()
        user.id_reviewed_by = current_user
        user.save()
        
        return {"message": message, "status": user.id_verification_status}
    
    return await verify_user()


@router.post("/unverify-user/{user_id}")
async def unverify_user(
    user_id: str,
    reason: Optional[str] = None,
    current_user: User = Depends(require_staff)
):
    """
    Reset user's ID verification status.
    Requires staff privileges.
    """
    @sync_to_async
    def reset_verification():
        try:
            user = User.objects.get(id=user_id)
        except User.DoesNotExist:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        
        # Reset verification fields
        user.is_verified = False
        user.id_verification_status = 'not_submitted'
        user.id_document = None
        user.id_document_type = ''  # Empty string instead of None to avoid constraint violation
        user.id_submitted_at = None
        user.id_reviewed_at = None
        user.id_reviewed_by = None
        user.id_rejection_reason = reason or 'Verification reset by administrator'
        user.save()
        
        return {"message": "User verification reset successfully"}
    
    return await reset_verification()
