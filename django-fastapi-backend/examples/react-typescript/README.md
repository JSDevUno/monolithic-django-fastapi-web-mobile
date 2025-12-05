# React TypeScript Integration Example

This example shows how to integrate the Django + FastAPI backend with a React TypeScript frontend.

## Setup

```bash
npm install axios
```

## Features

- httpOnly cookie authentication (secure for web)
- Automatic token refresh
- Request/response interceptors
- TypeScript type safety
- Error handling

## Usage

```typescript
import { authService } from './api/auth.service';
import { userService } from './api/user.service';

// Login
const { access_token } = await authService.login({
  email: 'user@example.com',
  password: 'password123'
});

// Get current user
const user = await userService.getCurrentUser();

// Update profile
await userService.updateProfile({
  first_name: 'John',
  last_name: 'Doe'
});

// Logout
await authService.logout();
```

## Files

- `axios-config.ts` - Axios instance with interceptors
- `auth.service.ts` - Authentication methods
- `user.service.ts` - User management methods
- `types/api.ts` - TypeScript interfaces

## Notes

- Tokens are stored in httpOnly cookies automatically
- No need to manually handle token storage
- CSRF protection included
- Automatic token refresh on 401 errors
