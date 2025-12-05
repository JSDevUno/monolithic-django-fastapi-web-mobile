/**
 * User Service
 * 
 * Handles user management operations.
 */
import api from './axios-config';

export interface User {
    id: string;
    email: string;
    username: string;
    first_name: string;
    last_name: string;
    role: string;
    is_verified: boolean;
    is_active: boolean;
    created_at: string;
}

export interface UserUpdate {
    first_name?: string;
    last_name?: string;
    phone?: string;
    preferences?: Record<string, any>;
}

class UserService {
    async getCurrentUser(): Promise<User> {
        const response = await api.get<User>('/api/v1/users/me');
        return response.data;
    }

    async updateProfile(data: UserUpdate): Promise<User> {
        const response = await api.put<User>('/api/v1/users/me', data);
        return response.data;
    }

    async getSessions(): Promise<any[]> {
        const response = await api.get('/api/v1/users/me/sessions');
        return response.data;
    }

    async revokeSession(sessionId: string): Promise<void> {
        await api.delete(`/api/v1/users/me/sessions/${sessionId}`);
    }

    // Admin methods
    async getUser(userId: string): Promise<User> {
        const response = await api.get<User>(`/api/v1/users/${userId}`);
        return response.data;
    }

    async listUsers(skip = 0, limit = 20): Promise<User[]> {
        const response = await api.get<User[]>('/api/v1/users/', {
            params: { skip, limit }
        });
        return response.data;
    }
}

export const userService = new UserService();
