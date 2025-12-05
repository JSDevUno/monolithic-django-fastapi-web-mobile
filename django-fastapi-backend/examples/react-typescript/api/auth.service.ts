/**
 * Authentication Service
 * 
 * Handles user authentication operations.
 */
import api from './axios-config';

export interface LoginRequest {
    email: string;
    password: string;
}

export interface RegisterRequest {
    email: string;
    username: string;
    password: string;
    password_confirm: string;
    first_name?: string;
    last_name?: string;
}

export interface TokenResponse {
    access_token: string;
    refresh_token: string;
    token_type: string;
    expires_in: number;
}

class AuthService {
    async login(data: LoginRequest): Promise<TokenResponse> {
        const response = await api.post<TokenResponse>('/api/v1/auth/login', data);
        return response.data;
    }

    async register(data: RegisterRequest): Promise<{ message: string }> {
        const response = await api.post('/api/v1/auth/register', data);
        return response.data;
    }

    async logout(): Promise<void> {
        await api.post('/api/v1/auth/logout');
    }

    async refreshToken(): Promise<TokenResponse> {
        const response = await api.post<TokenResponse>('/api/v1/auth/refresh');
        return response.data;
    }

    async requestPasswordReset(email: string): Promise<{ message: string }> {
        const response = await api.post('/api/v1/auth/password-reset', { email });
        return response.data;
    }
}

export const authService = new AuthService();
