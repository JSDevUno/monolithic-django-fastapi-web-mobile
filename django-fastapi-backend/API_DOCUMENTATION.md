"""
API Documentation

Complete REST API reference for the Django + FastAPI backend.
"""

# 📚 API Documentation

**Base URL:** `http://localhost:8000`  
**API Version:** v1

## 🔐 Authentication

All authenticated endpoints require either:
- **Web**: httpOnly cookie (set automatically on login)
- **Mobile**: Bearer token in Authorization header

### Endpoints

#### POST /api/v1/auth/register
Register a new user account.

**Request:**
```json
{
  "email": "user@example.com",
  "username": "johndoe",
  "password": "SecurePass123!",
  "password_confirm": "SecurePass123!"
}
```

**Response:** `201 Created`
```json
{
  "message": "Registration successful",
  "success": true
}
```

#### POST /api/v1/auth/login
Login with email and password.

**Request:**
```json
{
  "email": "user@example.com",
  "password": "SecurePass123!"
}
```

**Response:** `200 OK`
```json
{
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh_token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "token_type": "bearer",
  "expires_in": 900
}
```

#### POST /api/v1/auth/refresh
Refresh access token using refresh token.

**Request:**
```json
{
  "refresh_token": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

**Response:** `200 OK` (same as login)

#### POST /api/v1/auth/logout
Logout current user.

**Headers:** `Authorization: Bearer {token}` or httpOnly cookie

**Response:** `200 OK`
```json
{
  "message": "Logged out successfully",
  "success": true
}
```

---

## 👤 Users

### GET /api/v1/users/me
Get current user profile.

**Headers:** `Authorization: Bearer {token}`

**Response:** `200 OK`
```json
{
  "id": "123e4567-e89b-12d3-a456-426614174000",
  "email": "user@example.com",
  "username": "johndoe",
  "first_name": "John",
  "last_name": "Doe",
  "role": "USER",
  "is_verified": true,
  "is_active": true,
  "created_at": "2024-01-01T12:00:00Z"
}
```

### PUT /api/v1/users/me
Update current user profile.

**Request:**
```json
{
  "first_name": "John",
  "last_name": "Doe",
  "phone": "+1234567890"
}
```

**Response:** `200 OK` (returns updated user)

### GET /api/v1/users/me/sessions
Get current user's active sessions.

**Response:** `200 OK`
```json
[
  {
    "id": "session-id",
    "device_type": "web",
    "ip_address": "192.168.1.1",
    "last_activity": "2024-01-15T10:30:00Z",
    "is_active": true
  }
]
```

### DELETE /api/v1/users/me/sessions/{session_id}
Revoke a specific session.

**Response:** `204 No Content`

### GET /api/v1/users/ (Admin Only)
List all users with pagination.

**Query Parameters:**
- `skip` (int): Offset for pagination (default: 0)
- `limit` (int): Number of results (default: 20, max: 100)

**Response:** `200 OK` (array of users)

### GET /api/v1/users/{user_id} (Staff Only)
Get specific user by ID.

**Response:** `200 OK` (user object)

### DELETE /api/v1/users/{user_id} (Admin Only)
Soft delete a user.

**Response:** `204 No Content`

---

## 🏥 Health Checks

### GET /health/
Overall system health.

**Response:** `200 OK`
```json
{
  "status": "healthy",
  "service": "Django FastAPI Backend"
}
```

### GET /health/db/
Database connectivity check.

### GET /health/redis/
Redis connectivity check.

### GET /api/v1/health
FastAPI health check.

---

## 🔒 Role-Based Access Control

| Role | Permissions |
|------|-------------|
| `SUPER_ADMIN` | Full system access |
| `ADMIN` | User management, system configuration |
| `STAFF` | View users, limited management |
| `USER` | Standard user features |
| `GUEST` | Read-only access |

---

## 📊 Response Format

### Success Response
```json
{
  "data": {},
  "message": "Success",
  "success": true
}
```

### Error Response
```json
{
  "error": true,
  "message": "Error description",
  "details": {},
  "status_code": 400
}
```

---

## 🚀 Interactive Documentation

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI Schema**: http://localhost:8000/openapi.json

---

For more examples, see the `examples/` directory.
