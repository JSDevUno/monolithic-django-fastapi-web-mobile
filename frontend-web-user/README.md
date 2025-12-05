# Frontend - React + TypeScript + Vite

Simple authentication demo frontend for testing the Django + FastAPI backend.

## Features

- ✅ User Registration
- ✅ User Login
- ✅ JWT Token Management
- ✅ Protected Dashboard
- ✅ User Profile Display
- ✅ Logout Functionality

## Quick Start

```bash
# Install dependencies (already done)
npm install

# Start development server
npm run dev
```

The app will be available at http://localhost:3001 (or 3000 if available)

## Project Structure

```
frontend/
├── src/
│   ├── components/
│   │   ├── Login.tsx          # Login form
│   │   ├── Register.tsx       # Registration form
│   │   └── Dashboard.tsx      # Protected dashboard
│   ├── services/
│   │   └── api.ts             # API service for backend communication
│   ├── App.tsx                # Main app component
│   ├── main.tsx               # Entry point
│   └── index.css              # Global styles
├── vite.config.ts             # Vite configuration
└── package.json               # Dependencies
```

## API Integration

The frontend connects to the backend at `http://localhost:8000/api/v1`

### Endpoints Used:

- `POST /auth/register` - User registration
- `POST /auth/login` - User login (returns JWT tokens)
- `GET /users/me` - Get current user profile
- `POST /auth/logout` - Logout and revoke tokens

## How It Works

1. **Registration Flow:**
   - User fills registration form
   - Frontend sends POST to `/api/v1/auth/register`
   - Success message shown, redirects to login

2. **Login Flow:**
   - User enters email and password
   - Frontend sends POST to `/api/v1/auth/login`
   - Backend returns access_token and refresh_token
   - Tokens stored in localStorage
   - User redirected to dashboard

3. **Dashboard:**
   - Frontend sends GET to `/api/v1/users/me` with Bearer token
   - Backend validates token and returns user profile
   - Profile displayed on dashboard

4. **Logout:**
   - Frontend sends POST to `/api/v1/auth/logout` with token
   - Backend revokes token
   - Tokens removed from localStorage
   - User redirected to login

## Token Management

Tokens are stored in `localStorage`:
- `access_token` - Short-lived token (15 minutes)
- `refresh_token` - Long-lived token (7 days)

The API service automatically includes the access token in the Authorization header for protected requests.

## Styling

Inline styles are used for simplicity. The design features:
- Gradient backgrounds
- Clean card-based layouts
- Responsive design
- Color-coded status badges

## Development

```bash
# Start dev server with hot reload
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview
```

## Testing the Backend

This frontend is designed to test all authentication features of the backend:

1. **Register a new user** - Tests user creation
2. **Login** - Tests JWT token generation
3. **View dashboard** - Tests protected endpoint access
4. **See profile** - Tests user data retrieval
5. **Logout** - Tests token revocation

## Environment

The API base URL is hardcoded to `http://localhost:8000/api/v1` in `src/services/api.ts`.

For production, you would:
1. Use environment variables
2. Configure CORS properly
3. Use HTTPS
4. Implement token refresh logic
5. Add error boundaries
6. Add loading states
7. Add form validation

## Next Steps

To enhance this frontend:

- [ ] Add token refresh logic
- [ ] Add form validation
- [ ] Add error boundaries
- [ ] Add loading spinners
- [ ] Add toast notifications
- [ ] Add routing (React Router)
- [ ] Add state management (Redux/Zustand)
- [ ] Add profile editing
- [ ] Add password reset
- [ ] Add email verification UI
- [ ] Add responsive mobile design
- [ ] Add dark mode
- [ ] Add unit tests

## Technologies

- **React 18** - UI library
- **TypeScript** - Type safety
- **Vite** - Build tool and dev server
- **Native Fetch API** - HTTP requests
- **CSS-in-JS** - Inline styles

No additional libraries needed for this simple demo!
