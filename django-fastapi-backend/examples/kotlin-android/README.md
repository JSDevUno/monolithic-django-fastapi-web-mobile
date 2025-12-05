# Kotlin Android Integration Example

This example shows how to integrate the Django + FastAPI backend with a Kotlin Android app.

## Setup

Add dependencies to `build.gradle`:

```gradle
implementation 'com.squareup.retrofit2:retrofit:2.9.0'
implementation 'com.squareup.retrofit2:converter-gson:2.9.0'
implementation 'com.squareup.okhttp3:logging-interceptor:4.11.0'
```

## Features

- Bearer token authentication
- Automatic token refresh
- Request/response interceptors
- Secure token storage
- Retrofit integration

## Usage

```kotlin
// Login
val response = authService.login(LoginRequest(
    email = "user@example.com",
    password = "password123"
))

// Store token
TokenManager.saveTokens(response.accessToken, response.refreshToken)

// Get current user (token added automatically)
val user = userService.getCurrentUser()

// Update profile
userService.updateProfile(UserUpdate(
    firstName = "John",
    lastName = "Doe"
))

// Logout
authService.logout()
TokenManager.clearTokens()
```

## Files

- `ApiClient.kt` - Retrofit client with interceptors
- `AuthInterceptor.kt` - JWT token injection
- `AuthService.kt` - Authentication API interface
- `UserService.kt` - User management API interface
- `TokenManager.kt` - Secure token storage

## Notes

- Tokens stored in EncryptedSharedPreferences
- Automatic token refresh on 401
- Bearer token added to all authenticated requests
