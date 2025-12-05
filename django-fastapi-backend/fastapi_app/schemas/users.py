"""
User Pydantic Schemas

Request and response schemas for user-related endpoints.
"""
from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime


class UserBase(BaseModel):
    """Base user schema with common fields."""
    
    email: EmailStr
    username: str
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    phone: Optional[str] = None


class UserResponse(UserBase):
    """User response schema (safe for external use)."""
    
    id: str = Field(..., description="User UUID")
    role: str = Field(..., description="User role")
    is_verified: bool = Field(..., description="Email verification status")
    is_active: bool = Field(..., description="Account active status")
    created_at: datetime = Field(..., description="Account creation date")
    last_login: Optional[datetime] = Field(None, description="Last login date")
    
    class Config:
        from_attributes = True  # Pydantic v2
        json_encoders = {
            # Handle UUID serialization
            type(None): lambda v: v
        }
        schema_extra = {
            "example": {
                "id": "123e4567-e89b-12d3-a456-426614174000",
                "email": "user@example.com",
                "username": "johndoe",
                "first_name": "John",
                "last_name": "Doe",
                "phone": "+1234567890",
                "role": "USER",
                "is_verified": True,
                "is_active": True,
                "created_at": "2024-01-01T12:00:00Z",
                "last_login": "2024-01-15T10:30:00Z"
            }
        }


class UserUpdate(BaseModel):
    """User update schema."""
    
    first_name: Optional[str] = Field(None, max_length=150)
    last_name: Optional[str] = Field(None, max_length=150)
    phone: Optional[str] = Field(None, max_length=17)
    preferences: Optional[dict] = Field(None, description="User preferences")
    
    class Config:
        schema_extra = {
            "example": {
                "first_name": "John",
                "last_name": "Doe",
                "phone": "+1234567890",
                "preferences": {
                    "theme": "dark",
                    "notifications": True
                }
            }
        }


class UserSessionResponse(BaseModel):
    """User session response schema."""
    
    id: str
    device_type: str
    ip_address: str
    user_agent: str
    last_activity: datetime
    is_active: bool
    created_at: datetime
    
    class Config:
        orm_mode = True


class PasswordChangeRequest(BaseModel):
    """Password change request schema."""
    
    current_password: str = Field(..., description="Current password")
    new_password: str = Field(..., min_length=8, description="New password")
    new_password_confirm: str = Field(..., description="New password confirmation")
