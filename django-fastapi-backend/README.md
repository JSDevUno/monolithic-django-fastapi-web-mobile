# 🚀 Django + FastAPI Full-Stack Application

A modern, production-ready full-stack application combining Django and FastAPI for the backend, with React frontends for both users and administrators.

## 📋 Table of Contents

- [What You'll Get](#what-youll-get)
- [Prerequisites](#prerequisites)
- [Step-by-Step Setup](#step-by-step-setup)
- [Running the Application](#running-the-application)
- [Accessing Your Application](#accessing-your-application)
- [Common Issues & Solutions](#common-issues--solutions)
- [Project Structure](#project-structure)

---

## 🎯 What You'll Get

After following this guide, you'll have:

- ✅ **Backend API** running on `http://localhost:8000`
- ✅ **User Frontend** running on `http://localhost:3000`
- ✅ **Admin Frontend** running on `http://localhost:3001`
- ✅ **PostgreSQL Database** with all tables created
- ✅ **Interactive API Documentation** (Swagger)
- ✅ **Email Testing** with Mailhog
- ✅ **File Storage** with MinIO
- ✅ **Background Tasks** with Celery

---

## 📦 Prerequisites

Before you start, you need to install these programs on your computer:

### 1. **Docker Desktop** (Required)

Docker runs all the backend services (database, API, etc.) in containers.

**Windows:**
1. Go to https://www.docker.com/products/docker-desktop/
2. Click "Download for Windows"
3. Run the installer
4. Restart your computer when prompted
5. Open Docker Desktop and wait for it to start

**Mac:**
1. Go to https://www.docker.com/products/docker-desktop/
2. Click "Download for Mac"
3. Drag Docker to Applications folder
4. Open Docker from Applications
5. Follow the setup wizard

**Verify Installation:**
```bash
docker --version
docker-compose --version
```
You should see version numbers (e.g., Docker version 24.0.0)

### 2. **Node.js** (Required for Frontends)

Node.js runs the React frontend applications.

**Download & Install:**
1. Go to https://nodejs.org/
2. Download the **LTS version** (recommended)
3. Run the installer
4. Keep clicking "Next" with default settings
5. Restart your computer

**Verify Installation:**
```bash
node --version
npm --version
```
You should see version numbers (e.g., v20.0.0)

### 3. **Git** (Optional but Recommended)

**Windows:**
1. Go to https://git-scm.com/download/win
2. Download and run the installer
3. Use default settings

**Mac:**
Git is usually pre-installed. If not:
```bash
brew install git
```

---

## 🛠️ Step-by-Step Setup

### Step 1: Get the Code

**Option A: If you have Git**
```bash
# Open Terminal (Mac) or Command Prompt (Windows)
cd Desktop
git clone <your-repository-url>
cd django-fastapi-backend
```

**Option B: If you downloaded a ZIP file**
1. Extract the ZIP file to your Desktop
2. Open Terminal/Command Prompt
3. Navigate to the folder:
```bash
cd Desktop/django-fastapi-backend
```

### Step 2: Start Docker Desktop

1. Open **Docker Desktop** application
2. Wait until you see "Docker Desktop is running" (green icon)
3. Keep it running in the background

### Step 3: Start the Backend

Open Terminal/Command Prompt in your project folder and run:

```bash
docker-compose up -d
```

**What this does:**
- Downloads all necessary images (first time only - takes 5-10 minutes)
- Starts PostgreSQL database
- Starts Redis cache
- Starts the Django + FastAPI backend
- Starts Celery workers
- Starts MinIO file storage
- Starts Mailhog email testing

**Wait for it to finish.** You'll see messages like:
```
✔ Container django_fastapi_postgres  Started
✔ Container django_fastapi_redis     Started
✔ Container django_fastapi_app       Started
```

**Verify it's running:**
```bash
docker-compose ps
```
All services should show "Up" status.

### Step 4: Create Database Tables

Run this command to create all database tables:

```bash
docker-compose exec app python manage.py migrate
```

You'll see messages like:
```
Running migrations:
  Applying contenttypes.0001_initial... OK
  Applying auth.0001_initial... OK
  ...
```

### Step 5: Create an Admin User

Create a superuser account to access the admin panel:

```bash
docker-compose exec app python manage.py createsuperuser
```

Follow the prompts:
```
Email: admin@example.com
Username: admin
Password: (type a password - it won't show on screen)
Password (again): (type the same password)
```

**Remember these credentials!** You'll need them to log in.

### Step 6: Install Frontend Dependencies

Open a **NEW** Terminal/Command Prompt window (keep the first one open).

**For User Frontend:**
```bash
cd frontend-web-user
npm install
```

Wait for it to finish (2-3 minutes).

**For Admin Frontend:**

Open **ANOTHER** Terminal/Command Prompt window.

```bash
cd frontend-web-admin
npm install
```

Wait for it to finish (2-3 minutes).

---

## 🎮 Running the Application

You need **3 Terminal/Command Prompt windows** open:

### Terminal 1: Backend (Already Running)

If you closed it, restart with:
```bash
docker-compose up
```

Keep this window open. You'll see logs from the backend.

### Terminal 2: User Frontend

```bash
cd frontend-web-user
npm run dev
```

You'll see:
```
  VITE v5.x.x  ready in xxx ms

  ➜  Local:   http://localhost:3000/
```

Keep this window open.

### Terminal 3: Admin Frontend

```bash
cd frontend-web-admin
npm run dev
```

You'll see:
```
  VITE v5.x.x  ready in xxx ms

  ➜  Local:   http://localhost:3001/
```

Keep this window open.

---

## 🌐 Accessing Your Application

Open your web browser and visit these URLs:

### Main Applications

| Service | URL | Description |
|---------|-----|-------------|
| **User Frontend** | http://localhost:3000 | Main user interface |
| **Admin Frontend** | http://localhost:3001 | Admin dashboard |
| **Backend API** | http://localhost:8000 | API server |
| **Swagger Docs** | http://localhost:8000/docs | Interactive API documentation |
| **Django Admin** | http://localhost:8000/admin | Django admin panel |

### Development Tools

| Service | URL | Credentials |
|---------|-----|-------------|
| **Mailhog** | http://localhost:8025 | Email testing (no login) |
| **MinIO Console** | http://localhost:9001 | minioadmin / minioadmin |
| **ReDoc** | http://localhost:8000/redoc | Alternative API docs |

### Database Access

**Connection Details:**
- Host: `localhost`
- Port: `5432`
- Database: `django_fastapi_db`
- Username: `postgres`
- Password: `postgres`

**Recommended Tools:**
- [pgAdmin](https://www.pgadmin.org/download/) - Full-featured GUI
- [DBeaver](https://dbeaver.io/download/) - Universal database tool
- [TablePlus](https://tableplus.com/) - Modern, native GUI

---

## 🧪 Testing the Application

### 1. Test User Registration

1. Go to http://localhost:3000
2. Click "Create Account"
3. Fill in the form:
   - Email: `test@example.com`
   - Username: `testuser`
   - Password: `Test123!`
4. Click "Create Account"
5. You should see "Registration Successful!"

### 2. Test User Login

1. Click "Sign In"
2. Enter your credentials
3. You should see the dashboard

### 3. Test Admin Login

1. Go to http://localhost:3001
2. Enter the superuser credentials you created earlier
3. You should see the admin dashboard with user management

### 4. Test API Documentation

1. Go to http://localhost:8000/docs
2. You'll see all available API endpoints
3. Click on any endpoint to test it
4. Click "Try it out" to make actual API calls

### 5. Test ID Verification

1. Log in to user frontend (http://localhost:3000)
2. Click "ID Verification" button
3. Upload an ID image
4. Go to admin frontend (http://localhost:3001)
5. Click "ID Review" in sidebar
6. You'll see the pending verification
7. Approve or reject it

---

## 🛑 Stopping the Application

### Stop Frontends

In each frontend terminal window, press:
```
Ctrl + C
```

### Stop Backend

```bash
docker-compose down
```

This stops all Docker containers.

**To stop and remove all data:**
```bash
docker-compose down -v
```
⚠️ Warning: This deletes the database!

---

## 🔄 Restarting the Application

### Start Backend
```bash
docker-compose up -d
```

### Start User Frontend
```bash
cd frontend-web-user
npm run dev
```

### Start Admin Frontend
```bash
cd frontend-web-admin
npm run dev
```

---

## ❗ Common Issues & Solutions

### Issue 1: "Port already in use"

**Error:** `Port 8000 is already allocated`

**Solution:**
```bash
# Stop all Docker containers
docker-compose down

# Find what's using the port
# Windows:
netstat -ano | findstr :8000

# Mac/Linux:
lsof -i :8000

# Kill the process or change the port in docker-compose.yml
```

### Issue 2: "Docker is not running"

**Error:** `Cannot connect to the Docker daemon`

**Solution:**
1. Open Docker Desktop application
2. Wait for it to fully start (green icon)
3. Try the command again

### Issue 3: "npm: command not found"

**Error:** `'npm' is not recognized`

**Solution:**
1. Install Node.js from https://nodejs.org/
2. Restart your terminal
3. Verify: `node --version`

### Issue 4: Frontend shows "Network Error"

**Solution:**
1. Check if backend is running: http://localhost:8000/health/
2. Check Docker containers: `docker-compose ps`
3. Restart backend: `docker-compose restart app`

### Issue 5: Database connection error

**Solution:**
```bash
# Restart PostgreSQL
docker-compose restart postgres

# Check if it's running
docker-compose ps postgres

# View logs
docker-compose logs postgres
```

### Issue 6: "Module not found" in frontend

**Solution:**
```bash
# Delete node_modules and reinstall
cd frontend-web-user
rm -rf node_modules package-lock.json
npm install

# Same for admin frontend
cd ../frontend-web-admin
rm -rf node_modules package-lock.json
npm install
```

### Issue 7: Can't access Swagger docs

**Solution:**
1. Make sure backend is running: `docker-compose ps app`
2. Check logs: `docker-compose logs app`
3. Restart: `docker-compose restart app`
4. Try: http://localhost:8000/docs

---

## 📁 Project Structure

```
django-fastapi-backend/
├── apps/                          # Django apps
│   ├── authentication/            # User authentication
│   ├── users/                     # User management
│   └── api/                       # Django REST API
├── fastapi_app/                   # FastAPI application
│   ├── routers/                   # API endpoints
│   │   ├── auth.py               # Authentication endpoints
│   │   ├── users.py              # User endpoints
│   │   └── admin.py              # Admin endpoints
│   └── main.py                    # FastAPI app configuration
├── frontend-web-user/             # User React frontend
│   ├── src/
│   │   ├── components/           # React components
│   │   ├── services/             # API services
│   │   └── contexts/             # React contexts
│   └── package.json
├── frontend-web-admin/            # Admin React frontend
│   ├── src/
│   │   ├── components/           # React components
│   │   ├── services/             # API services
│   │   └── contexts/             # React contexts
│   └── package.json
├── config/                        # Django configuration
│   ├── settings/                 # Settings files
│   ├── urls.py                   # URL routing
│   └── asgi.py                   # ASGI configuration
├── docker-compose.yml             # Docker services
├── Dockerfile                     # Docker image
├── manage.py                      # Django management
└── README.md                      # This file
```

---

## 🎓 Learning Resources

### For Beginners

- **Docker Basics:** https://docs.docker.com/get-started/
- **React Tutorial:** https://react.dev/learn
- **REST API Basics:** https://restfulapi.net/

### For Developers

- **Django Docs:** https://docs.djangoproject.com/
- **FastAPI Docs:** https://fastapi.tiangolo.com/
- **React Docs:** https://react.dev/

---

## 🔐 Security Notes

**⚠️ IMPORTANT: This setup is for DEVELOPMENT ONLY**

Before deploying to production:

1. Change all passwords in `.env` file
2. Set `DEBUG=False` in Django settings
3. Use proper SSL certificates
4. Set up proper CORS origins
5. Use environment-specific secrets
6. Enable rate limiting
7. Set up proper logging
8. Use a production database
9. Configure proper backups
10. Set up monitoring

---

## 📞 Getting Help

If you're stuck:

1. **Check the logs:**
   ```bash
   docker-compose logs app
   docker-compose logs postgres
   ```

2. **Restart everything:**
   ```bash
   docker-compose down
   docker-compose up -d
   ```

3. **Check if services are running:**
   ```bash
   docker-compose ps
   ```

4. **Test the backend:**
   ```bash
   curl http://localhost:8000/health/
   ```

---

## ✅ Quick Start Checklist

- [ ] Docker Desktop installed and running
- [ ] Node.js installed
- [ ] Project files downloaded
- [ ] Backend started: `docker-compose up -d`
- [ ] Database migrated: `docker-compose exec app python manage.py migrate`
- [ ] Superuser created: `docker-compose exec app python manage.py createsuperuser`
- [ ] User frontend dependencies installed: `cd frontend-web-user && npm install`
- [ ] Admin frontend dependencies installed: `cd frontend-web-admin && npm install`
- [ ] User frontend running: `npm run dev` in frontend-web-user
- [ ] Admin frontend running: `npm run dev` in frontend-web-admin
- [ ] Can access http://localhost:3000
- [ ] Can access http://localhost:3001
- [ ] Can access http://localhost:8000/docs

---

## 🎉 You're All Set!

Congratulations! You now have a fully functional full-stack application running.

**Next Steps:**
1. Explore the user interface at http://localhost:3000
2. Check out the admin panel at http://localhost:3001
3. Play with the API at http://localhost:8000/docs
4. Start building your own features!

**Happy Coding! 🚀**
