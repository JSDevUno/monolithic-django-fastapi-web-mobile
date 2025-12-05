/**
 * Authentication API Service
 */
package com.example.api

import retrofit2.http.Body
import retrofit2.http.POST

data class LoginRequest(
    val email: String,
    val password: String
)

data class RegisterRequest(
    val email: String,
    val username: String,
    val password: String,
    val password_confirm: String
)

data class TokenResponse(
    val access_token: String,
    val refresh_token: String,
    val token_type: String,
    val expires_in: Int
)

interface AuthService {
    @POST("/api/v1/auth/login")
    suspend fun login(@Body request: LoginRequest): TokenResponse
    
    @POST("/api/v1/auth/register")
    suspend fun register(@Body request: RegisterRequest): Map<String, Any>
    
    @POST("/api/v1/auth/logout")
    suspend fun logout()
    
    @POST("/api/v1/auth/refresh")
    suspend fun refreshToken(): TokenResponse
}
