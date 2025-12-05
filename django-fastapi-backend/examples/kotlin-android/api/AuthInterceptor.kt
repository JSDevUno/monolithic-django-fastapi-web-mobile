/**
 * Auth Interceptor
 * 
 * Adds JWT Bearer token to every request.
 */
package com.example.api

import okhttp3.Interceptor
import okhttp3.Response

class AuthInterceptor : Interceptor {
    override fun intercept(chain: Interceptor.Chain): Response {
        val originalRequest = chain.request()
        
        // Skip auth for login/register endpoints
        if (originalRequest.url.encodedPath.contains("/auth/login") ||
            originalRequest.url.encodedPath.contains("/auth/register")) {
            return chain.proceed(originalRequest)
        }
        
        // Get token from storage
        val token = TokenManager.getAccessToken()
        
        // Add Authorization header if token exists
        val request = if (token != null) {
            originalRequest.newBuilder()
                .header("Authorization", "Bearer $token")
                .build()
        } else {
            originalRequest
        }
        
        val response = chain.proceed(request)
        
        // Handle 401 - try to refresh token
        if (response.code == 401 && token != null) {
            response.close()
            
            // Attempt token refresh
            val refreshed = refreshToken()
            
            if (refreshed) {
                // Retry with new token
                val newToken = TokenManager.getAccessToken()
                val newRequest = originalRequest.newBuilder()
                    .header("Authorization", "Bearer $newToken")
                    .build()
                return chain.proceed(newRequest)
            }
        }
        
        return response
    }
    
    private fun refreshToken(): Boolean {
        // Implement token refresh logic
        // Call /api/v1/auth/refresh with refresh token
        return false // Placeholder
    }
}
