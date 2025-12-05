// Admin API Service
const API_BASE_URL = 'http://localhost:8000/api/v1';

export interface LoginData {
  email: string;
  password: string;
}

export interface TokenResponse {
  access_token: string;
  refresh_token: string;
  token_type: string;
  expires_in: number;
}

export interface User {
  id: string;
  email: string;
  username: string;
  first_name: string;
  last_name: string;
  role: string;
  is_verified: boolean;
  is_active: boolean;
  is_staff: boolean;
  created_at: string;
}

class AdminApiService {
  private getAuthHeader(): HeadersInit {
    const token = localStorage.getItem('admin_access_token');
    return token ? { Authorization: `Bearer ${token}` } : {};
  }

  async login(data: LoginData): Promise<TokenResponse> {
    const response = await fetch(`${API_BASE_URL}/auth/login`, {
      method: 'POST',
      mode: 'cors',
      credentials: 'include',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(data),
    });

    if (!response.ok) {
      const error = await response.json().catch(() => ({ detail: 'Login failed' }));
      throw new Error(error.detail || 'Login failed');
    }

    const tokens = await response.json();
    
    // Store tokens with admin prefix
    localStorage.setItem('admin_access_token', tokens.access_token);
    localStorage.setItem('admin_refresh_token', tokens.refresh_token);
    
    return tokens;
  }

  async getProfile(): Promise<User> {
    const response = await fetch(`${API_BASE_URL}/users/me`, {
      mode: 'cors',
      credentials: 'include',
      headers: {
        'Content-Type': 'application/json',
        ...this.getAuthHeader(),
      },
    });

    if (!response.ok) {
      const error = await response.json();
      throw new Error(error.detail || 'Failed to fetch profile');
    }

    return response.json();
  }

  async logout(): Promise<void> {
    try {
      await fetch(`${API_BASE_URL}/auth/logout`, {
        method: 'POST',
        mode: 'cors',
        credentials: 'include',
        headers: {
          'Content-Type': 'application/json',
          ...this.getAuthHeader(),
        },
      });
    } finally {
      localStorage.removeItem('admin_access_token');
      localStorage.removeItem('admin_refresh_token');
    }
  }

  async getUsers(skip = 0, limit = 100): Promise<User[]> {
    const response = await fetch(
      `${API_BASE_URL}/admin/users?skip=${skip}&limit=${limit}`,
      {
        mode: 'cors',
        credentials: 'include',
        headers: {
          'Content-Type': 'application/json',
          ...this.getAuthHeader(),
        },
      }
    );

    if (!response.ok) {
      throw new Error('Failed to fetch users');
    }

    return response.json();
  }

  async getStats(): Promise<any> {
    const response = await fetch(`${API_BASE_URL}/admin/stats`, {
      mode: 'cors',
      credentials: 'include',
      headers: {
        'Content-Type': 'application/json',
        ...this.getAuthHeader(),
      },
    });

    if (!response.ok) {
      throw new Error('Failed to fetch stats');
    }

    return response.json();
  }

  async getAnalytics(): Promise<any> {
    const response = await fetch(`${API_BASE_URL}/admin/analytics`, {
      mode: 'cors',
      credentials: 'include',
      headers: {
        'Content-Type': 'application/json',
        ...this.getAuthHeader(),
      },
    });

    if (!response.ok) {
      throw new Error('Failed to fetch analytics');
    }

    return response.json();
  }

  async updateUser(userId: string, data: any): Promise<User> {
    const response = await fetch(`${API_BASE_URL}/admin/users/${userId}`, {
      method: 'PUT',
      mode: 'cors',
      credentials: 'include',
      headers: {
        'Content-Type': 'application/json',
        ...this.getAuthHeader(),
      },
      body: JSON.stringify(data),
    });

    if (!response.ok) {
      throw new Error('Failed to update user');
    }

    return response.json();
  }

  async deleteUser(userId: string): Promise<void> {
    const response = await fetch(`${API_BASE_URL}/admin/users/${userId}`, {
      method: 'DELETE',
      mode: 'cors',
      credentials: 'include',
      headers: this.getAuthHeader(),
    });

    if (!response.ok) {
      throw new Error('Failed to delete user');
    }
  }

  async getPendingVerifications(): Promise<any[]> {
    const response = await fetch(`${API_BASE_URL}/admin/pending-verifications`, {
      mode: 'cors',
      credentials: 'include',
      headers: {
        'Content-Type': 'application/json',
        ...this.getAuthHeader(),
      },
    });

    if (!response.ok) {
      throw new Error('Failed to fetch pending verifications');
    }

    return response.json();
  }

  async verifyID(userId: string, action: 'approve' | 'reject', reason?: string): Promise<any> {
    const response = await fetch(`${API_BASE_URL}/admin/verify-id/${userId}?action=${action}${reason ? `&reason=${encodeURIComponent(reason)}` : ''}`, {
      method: 'POST',
      mode: 'cors',
      credentials: 'include',
      headers: {
        'Content-Type': 'application/json',
        ...this.getAuthHeader(),
      },
    });

    if (!response.ok) {
      throw new Error('Failed to verify ID');
    }

    return response.json();
  }

  async unverifyUser(userId: string, reason?: string): Promise<any> {
    const url = new URL(`${API_BASE_URL}/admin/unverify-user/${userId}`);
    if (reason) {
      url.searchParams.append('reason', reason);
    }
    
    const response = await fetch(url.toString(), {
      method: 'POST',
      mode: 'cors',
      credentials: 'include',
      headers: {
        'Content-Type': 'application/json',
        ...this.getAuthHeader(),
      },
    });

    if (!response.ok) {
      throw new Error('Failed to unverify user');
    }

    return response.json();
  }

  isAuthenticated(): boolean {
    return !!localStorage.getItem('admin_access_token');
  }
}

export const adminApi = new AdminApiService();
