# 🚀 Full-Stack Monolithic Boilerplate

A production-ready monolithic boilerplate combining Django + FastAPI backend with React frontends (User & Admin) and Android mobile app documentation.

## 📋 Overview

This is a complete full-stack application boilerplate featuring:

- **Backend**: Django + FastAPI hybrid with PostgreSQL, Redis, Celery
- **User Frontend**: React + TypeScript + Vite with Tailwind CSS
- **Admin Frontend**: React + TypeScript + Vite with Tailwind CSS  
- **Mobile**: Android Kotlin documentation and integration guides
- **Infrastructure**: Docker Compose for local development
- **Storage**: MinIO for file storage
- **Email**: Mailhog for email testing

## 🎯 What's Included

### 🔐 Authentication & Authorization
- ✅ **JWT Authentication** - Access tokens (15 min) + Refresh tokens (7 days)
- ✅ **User Registration** - Email, username, password with validation
- ✅ **User Login** - Secure authentication with token generation
- ✅ **Token Refresh** - Automatic token renewal without re-login
- ✅ **Session Management** - Track and manage user sessions
- ✅ **Logout** - Token revocation and cleanup
- ✅ **Email Verification** - Ready-to-use email verification flow
- ✅ **Password Reset** - Secure password reset with email tokens
- ✅ **Role-Based Access Control** - User, Staff, Admin roles
- ✅ **Protected Routes** - Middleware for route protection

### 👤 User Management
- ✅ **User Profile** - View and edit user information
- ✅ **Profile Updates** - Update name, email, password
- ✅ **User List** - Admin view of all users with pagination
- ✅ **User Search** - Search users by email, username, name
- ✅ **User Filtering** - Filter by role, status, verification
- ✅ **User Deletion** - Soft/hard delete with admin privileges
- ✅ **User Statistics** - Track registrations, active users, etc.

### 🆔 ID Verification System
- ✅ **Document Upload** - Upload passport, driver's license, national ID
- ✅ **File Validation** - Type, size, and format validation
- ✅ **Verification Status** - Track: not_submitted, pending, approved, rejected
- ✅ **Admin Review Panel** - View and review pending verifications
- ✅ **Approve/Reject** - Admin can approve or reject with reasons
- ✅ **Image Preview** - View uploaded documents in admin panel
- ✅ **Resubmission** - Users can resubmit after rejection
- ✅ **Status Notifications** - Real-time status updates

### 📊 Admin Dashboard
- ✅ **System Statistics** - Total users, active users, verifications
- ✅ **Analytics Dashboard** - User growth, registration trends
- ✅ **User Management** - Complete CRUD operations
- ✅ **ID Review Queue** - Pending verifications with images
- ✅ **Quick Actions** - Approve, reject, delete, edit users
- ✅ **Search & Filter** - Advanced user search capabilities
- ✅ **Responsive Design** - Works on desktop, tablet, mobile
- ✅ **Dark Mode** - Toggle between light and dark themes

### 🎨 User Frontend Features
- ✅ **Modern UI** - Clean, professional design with Tailwind CSS
- ✅ **Registration Form** - User-friendly signup with validation
- ✅ **Login Form** - Secure login with error handling
- ✅ **User Dashboard** - Profile display with working features list
- ✅ **ID Verification Upload** - Drag-and-drop or file picker
- ✅ **Verification Status** - Real-time status with visual indicators
- ✅ **Dark Mode Toggle** - Persistent theme preference
- ✅ **Responsive Design** - Mobile-first, works on all devices
- ✅ **Loading States** - Smooth loading indicators
- ✅ **Error Handling** - User-friendly error messages
- ✅ **Success Notifications** - Visual feedback for actions
- ✅ **WebSocket Ready** - Can integrate real-time features

### 🛠️ Backend Infrastructure
- ✅ **Django 5.1** - Robust ORM, admin panel, migrations
- ✅ **FastAPI 0.115** - High-performance async API endpoints
- ✅ **PostgreSQL 16** - Reliable relational database with pgvector
- ✅ **Redis 7** - Caching, sessions, and message broker
- ✅ **Celery 5.4** - Background task processing
- ✅ **Celery Beat** - Scheduled periodic tasks
- ✅ **MinIO** - S3-compatible file storage for development
- ✅ **Mailhog** - Email testing server for development
- ✅ **Docker Compose** - One-command setup for all services
- ✅ **Health Checks** - Service health monitoring endpoints

### 📡 API Features
- ✅ **RESTful API** - Clean, consistent API design
- ✅ **Swagger UI** - Interactive API documentation at /docs
- ✅ **ReDoc** - Alternative API documentation at /redoc
- ✅ **OpenAPI Schema** - Auto-generated API specifications
- ✅ **CORS Configuration** - Secure cross-origin requests
- ✅ **Request Validation** - Pydantic models for data validation
- ✅ **Error Handling** - Consistent error responses
- ✅ **Pagination** - Built-in pagination for list endpoints
- ✅ **File Upload** - Multipart form data support
- ✅ **Rate Limiting** - Ready for rate limiting implementation
- ✅ **WebSocket Support** - Real-time communication endpoints
- ✅ **Async Endpoints** - High-performance async API routes

### 🔒 Security Features
- ✅ **Password Hashing** - PBKDF2 with salt
- ✅ **JWT Tokens** - Secure token-based authentication
- ✅ **Token Rotation** - Refresh tokens rotate on use
- ✅ **CORS Protection** - Configurable allowed origins
- ✅ **CSRF Protection** - Django CSRF middleware
- ✅ **SQL Injection Protection** - ORM-based queries
- ✅ **XSS Protection** - Input sanitization
- ✅ **Secure Headers** - Security headers configured
- ✅ **File Validation** - Type and size validation for uploads
- ✅ **Environment Variables** - Secrets stored securely

### 🧪 Testing & Quality
- ✅ **Pytest Setup** - Ready for unit and integration tests
- ✅ **Test Examples** - Sample test files included
- ✅ **API Testing** - Example API test scripts
- ✅ **Coverage Ready** - Coverage.py configuration
- ✅ **Linting Ready** - ESLint for frontend, Flake8 for backend
- ✅ **Type Checking** - TypeScript for frontend, type hints for backend

### 📱 Mobile Documentation
- 📚 **Android Setup Guide** - Complete Android Studio setup
- 📚 **API Integration Guide** - Retrofit integration examples
- 📚 **Authentication Flow** - JWT implementation for Android
- 📚 **Architecture Guide** - MVVM pattern recommendations
- 📚 **Security Best Practices** - Secure storage, network security
- 📚 **Kotlin Examples** - Code snippets and examples
- 📚 **Jetpack Compose** - Modern UI framework guidance

### 🚀 Developer Experience
- ✅ **Hot Reload** - Frontend auto-refresh on changes
- ✅ **Docker Development** - Consistent dev environment
- ✅ **Environment Templates** - .env.example files provided
- ✅ **Makefile Commands** - Shortcuts for common tasks
- ✅ **Comprehensive Docs** - README files in each directory
- ✅ **Code Organization** - Clean, modular structure
- ✅ **Git Ready** - .gitignore files configured
- ✅ **VS Code Ready** - Workspace settings included

### 📦 Production Ready
- ✅ **Docker Production** - Production Dockerfile included
- ✅ **Environment Configs** - Separate dev/prod settings
- ✅ **Static Files** - Whitenoise for static file serving
- ✅ **Database Migrations** - Version-controlled schema changes
- ✅ **Logging** - Structured logging configuration
- ✅ **Error Tracking** - Sentry integration ready
- ✅ **Monitoring** - Health check endpoints
- ✅ **Scalability** - Async support, caching, background tasks

## 🏗️ Architecture

```
monolithic-django-fastapi-web-mobile/
├── django-fastapi-backend/       # Backend API
│   ├── apps/                     # Django apps
│   │   ├── authentication/       # Auth logic
│   │   ├── users/               # User models
│   │   └── api/                 # Django REST endpoints
│   ├── fastapi_app/             # FastAPI application
│   │   ├── routers/             # API routes
│   │   │   ├── auth.py         # Auth endpoints
│   │   │   ├── users.py        # User endpoints
│   │   │   └── admin.py        # Admin endpoints
│   │   └── main.py             # FastAPI config
│   ├── config/                  # Django settings
│   ├── docker-compose.yml       # Docker services
│   └── requirements/            # Python dependencies
│
├── frontend-web-user/           # User React app
│   ├── src/
│   │   ├── components/         # React components
│   │   │   ├── Login.tsx
│   │   │   ├── Register.tsx
│   │   │   ├── Dashboard.tsx
│   │   │   └── IDVerification.tsx
│   │   ├── services/           # API services
│   │   ├── contexts/           # React contexts (Theme)
│   │   └── App.tsx
│   └── package.json
│
├── frontend-web-admin/          # Admin React app
│   ├── src/
│   │   ├── components/         # React components
│   │   │   ├── AdminLogin.tsx
│   │   │   ├── AdminDashboard.tsx
│   │   │   ├── AdminDashboardComplete.tsx
│   │   │   └── IDReview.tsx
│   │   ├── services/           # API services
│   │   ├── contexts/           # React contexts (Theme)
│   │   └── App.tsx
│   └── package.json
│
└── mobile-android-kotlin/       # Android documentation
    ├── README.md               # Overview
    └── SETUP_GUIDE.md         # Setup instructions
```

## 🚀 Quick Start

### Prerequisites

1. **Docker Desktop** - [Download](https://www.docker.com/products/docker-desktop/)
2. **Node.js (v20+)** - [Download](https://nodejs.org/)
3. **Git** (optional) - [Download](https://git-scm.com/)

### Installation

#### 1. Clone or Download
```bash
git clone <repository-url>
cd monolithic-django-fastapi-web-mobile
```

#### 2. Start Backend
```bash
cd django-fastapi-backend
docker-compose up -d
```

Wait for all services to start (first time takes 5-10 minutes).

#### 3. Setup Database
```bash
# Run migrations
docker-compose exec app python manage.py migrate

# Create admin user
docker-compose exec app python manage.py createsuperuser
```

#### 4. Start User Frontend
```bash
cd ../frontend-web-user
npm install
npm run dev
```

#### 5. Start Admin Frontend
```bash
cd ../frontend-web-admin
npm install
npm run dev
```

## 🌐 Access Points

| Service | URL | Credentials |
|---------|-----|-------------|
| **User Frontend** | http://localhost:3000 | Register new account |
| **Admin Frontend** | http://localhost:3001 | Superuser credentials |
| **Backend API** | http://localhost:8000 | - |
| **Swagger Docs** | http://localhost:8000/docs | - |
| **ReDoc** | http://localhost:8000/redoc | - |
| **Django Admin** | http://localhost:8000/admin | Superuser credentials |
| **Mailhog** | http://localhost:8025 | No login |
| **MinIO Console** | http://localhost:9001 | minioadmin / minioadmin |

## 📡 API Endpoints

### Authentication
- `POST /api/v1/auth/register` - Register new user
- `POST /api/v1/auth/login` - Login (returns JWT tokens)
- `POST /api/v1/auth/refresh` - Refresh access token
- `POST /api/v1/auth/logout` - Logout and revoke tokens
- `POST /api/v1/auth/password-reset` - Request password reset
- `POST /api/v1/auth/verify-email` - Verify email

### User Profile
- `GET /api/v1/users/me` - Get current user profile
- `PUT /api/v1/users/me` - Update profile
- `GET /api/v1/users/me/sessions` - Get active sessions
- `DELETE /api/v1/users/me/sessions/{id}` - Revoke session

### ID Verification
- `POST /api/v1/users/me/upload-id` - Upload ID document
- `GET /api/v1/users/me/verification-status` - Get verification status

### Admin (Staff Only)
- `GET /api/v1/admin/users` - List all users
- `GET /api/v1/admin/users/{id}` - Get user details
- `PUT /api/v1/admin/users/{id}` - Update user
- `DELETE /api/v1/admin/users/{id}` - Delete user
- `GET /api/v1/admin/stats` - System statistics
- `GET /api/v1/admin/analytics` - Analytics data
- `GET /api/v1/admin/pending-verifications` - Pending ID verifications
- `POST /api/v1/admin/verify-id/{id}` - Approve/reject ID
- `POST /api/v1/admin/unverify-user/{id}` - Reset verification

### WebSocket (Real-Time)
- `WS /ws/echo` - Simple echo test (no auth)
- `WS /ws/chat/{user_id}` - Real-time chat with broadcasting
- `WS /ws/notifications/{user_id}` - Live notifications channel
- `WS /ws/stream` - Streaming responses (perfect for AI)

## 🛠️ Technology Stack

### Backend
- **Framework**: Django 5.1 + FastAPI 0.115
- **Database**: PostgreSQL 16
- **Cache**: Redis 7
- **Task Queue**: Celery 5.4
- **Storage**: MinIO (S3-compatible)
- **Email**: Mailhog (development)
- **Authentication**: JWT (djangorestframework-simplejwt)
- **API Docs**: Swagger UI + ReDoc
- **Real-Time**: WebSocket (ASGI + FastAPI)
- **Server**: Uvicorn (async ASGI server)

### Frontend (Both User & Admin)
- **Framework**: React 19
- **Language**: TypeScript 5.9
- **Build Tool**: Vite 7
- **Styling**: Tailwind CSS 4
- **Icons**: Lucide React
- **HTTP Client**: Native Fetch API

### Mobile
- **Platform**: Android
- **Language**: Kotlin
- **Architecture**: MVVM
- **HTTP Client**: Retrofit 2
- **DI**: Hilt/Koin
- **UI**: Jetpack Compose

## 🔐 Security Features

- JWT access tokens (15 min expiry)
- JWT refresh tokens (7 day expiry)
- Token rotation on refresh
- Secure password hashing (PBKDF2)
- CORS configuration
- Rate limiting ready
- SQL injection protection
- XSS protection
- CSRF protection
- Secure file upload validation
- Role-based access control

## 🧪 Testing

### Backend Tests
```bash
cd django-fastapi-backend
docker-compose exec app pytest
```

### Frontend Tests
```bash
# User frontend
cd frontend-web-user
npm run test

# Admin frontend
cd frontend-web-admin
npm run test
```

### WebSocket Testing
```bash
# Open the WebSocket test client in your browser
open django-fastapi-backend/examples/websocket-test.html

# Or test with JavaScript
const ws = new WebSocket('ws://localhost:8000/ws/echo');
ws.onmessage = (event) => console.log(event.data);
ws.send('Hello WebSocket!');
```

## 📦 Docker Services

The backend runs these services via Docker Compose:

- **app** - Django + FastAPI application (port 8000)
- **postgres** - PostgreSQL database (port 5432)
- **redis** - Redis cache (port 6379)
- **celery** - Background task worker
- **celery-beat** - Periodic task scheduler
- **minio** - S3-compatible file storage (port 9000, 9001)
- **mailhog** - Email testing server (port 1025, 8025)

## 🌐 WebSocket Real-Time Features

### Available WebSocket Endpoints

#### 1. Echo Test (`/ws/echo`)
Simple echo server for testing WebSocket connections.
```javascript
const ws = new WebSocket('ws://localhost:8000/ws/echo');
ws.onmessage = (event) => console.log(event.data);
ws.send('Hello!'); // Receives: "Echo: Hello!"
```

#### 2. Real-Time Chat (`/ws/chat/{user_id}`)
Multi-user chat with broadcasting support.
```javascript
const ws = new WebSocket('ws://localhost:8000/ws/chat/user123');
ws.onmessage = (event) => {
  const data = JSON.parse(event.data);
  console.log(`${data.user_id}: ${data.content}`);
};
ws.send(JSON.stringify({
  type: 'message',
  content: 'Hello everyone!'
}));
```

#### 3. Live Notifications (`/ws/notifications/{user_id}`)
Real-time notification delivery system.
```javascript
const ws = new WebSocket('ws://localhost:8000/ws/notifications/user123');
ws.onmessage = (event) => {
  const notification = JSON.parse(event.data);
  showNotification(notification.title, notification.message);
};
```

#### 4. Streaming (`/ws/stream`)
Perfect for AI streaming responses (ChatGPT-style).
```javascript
const ws = new WebSocket('ws://localhost:8000/ws/stream');
ws.onmessage = (event) => {
  // Append streaming text to UI
  document.getElementById('output').textContent += event.data;
};
ws.send(JSON.stringify({prompt: 'Tell me a story'}));
```

### Send Notifications from Backend
```python
# From anywhere in your Django/FastAPI code
from fastapi_app.routers.websocket import send_notification_to_user

await send_notification_to_user("user123", {
    "type": "notification",
    "title": "New Message",
    "message": "You have a new message"
})
```

### Test WebSocket
Open the included test client:
```bash
# Open in browser
open django-fastapi-backend/examples/websocket-test.html
```

The test client provides a beautiful interface to test all WebSocket endpoints with real-time message display.

## 🔄 Development Workflow

### Backend Changes
```bash
# View logs
docker-compose logs -f app

# Restart service
docker-compose restart app

# Run migrations
docker-compose exec app python manage.py makemigrations
docker-compose exec app python manage.py migrate

# Create superuser
docker-compose exec app python manage.py createsuperuser

# Django shell
docker-compose exec app python manage.py shell
```

### Frontend Changes
Hot reload is enabled by default. Just save your files and see changes instantly.

## 🛑 Stopping Services

### Stop Frontends
Press `Ctrl + C` in each terminal running `npm run dev`

### Stop Backend
```bash
cd django-fastapi-backend
docker-compose down
```

### Stop and Remove Data
```bash
docker-compose down -v
```
⚠️ Warning: This deletes the database!

## 📱 Mobile Development

See `mobile-android-kotlin/` directory for:
- Setup guide
- API integration examples
- Authentication implementation
- Architecture recommendations
- Security best practices

## 🚢 Deployment

### Backend
- Use production-ready WSGI server (Gunicorn)
- Set `DEBUG=False`
- Configure proper database (managed PostgreSQL)
- Use Redis for caching
- Set up proper file storage (AWS S3, Google Cloud Storage)
- Configure email service (SendGrid, AWS SES)
- Set up SSL/TLS certificates
- Configure environment variables
- Enable rate limiting
- Set up monitoring (Sentry, DataDog)

### Frontend
```bash
# Build for production
npm run build

# Deploy dist/ folder to:
# - Vercel
# - Netlify
# - AWS S3 + CloudFront
# - Your own server
```

## 📚 Documentation

- **Backend**: `django-fastapi-backend/README.md`
- **User Frontend**: `frontend-web-user/README.md`
- **Admin Frontend**: `frontend-web-admin/README.md`
- **Mobile**: `mobile-android-kotlin/README.md`
- **API Docs**: http://localhost:8000/docs (when running)

## 🐛 Common Issues

### Port Already in Use
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Mac/Linux
lsof -i :8000
kill -9 <PID>
```

### Docker Not Running
1. Open Docker Desktop
2. Wait for it to start
3. Try command again

### Database Connection Error
```bash
docker-compose restart postgres
docker-compose logs postgres
```

### Frontend Network Error
1. Check backend is running: http://localhost:8000/health/
2. Check CORS settings in backend
3. Restart backend: `docker-compose restart app`

## 🤝 Contributing

This is a boilerplate project. Feel free to:
- Fork and customize
- Add new features
- Improve documentation
- Report issues
- Submit pull requests

## 📄 License

This project is open source and available under the MIT License.

## 🎓 Learning Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [React Documentation](https://react.dev/)
- [Docker Documentation](https://docs.docker.com/)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)

## ✨ Features Roadmap

### Implemented ✅
- User authentication (JWT)
- User registration & login
- Profile management
- ID verification system
- Admin panel
- User management
- Dark mode
- Session management
- File upload
- Email testing
- API documentation
- WebSocket support (real-time)
- Async API endpoints

### Planned 🔜
- [ ] Two-factor authentication (2FA)
- [ ] Social login (Google, Facebook)
- [ ] Advanced analytics
- [ ] Export data (CSV, PDF)
- [ ] Audit logs
- [ ] API rate limiting
- [ ] Internationalization (i18n)
- [ ] Mobile app implementation
- [ ] Payment integration

## 📞 Support

For issues and questions:
1. Check the documentation in each directory
2. Review API docs at http://localhost:8000/docs
3. Check Docker logs: `docker-compose logs`
4. Open an issue on GitHub

---

**Built with ❤️ for rapid full-stack development**

**Status**: Production-Ready Boilerplate  
**Version**: 1.0.0  
**Last Updated**: December 5, 2025
