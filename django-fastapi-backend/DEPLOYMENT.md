# 🚀 Deployment Guide

## Quick Deployment Options

### Option 1: Docker (Recommended for VPS)

```bash
# 1. Clone repository on server
git clone <your-repo> && cd django-fastapi-backend

# 2. Set environment variables
cp .env.example .env
# Edit .env with production values

# 3. Build and run with Docker Compose
docker-compose -f docker-compose.prod.yml up -d

# 4. Run migrations
docker-compose exec app python manage.py migrate

# 5. Create superuser
docker-compose exec app python manage.py create_superuser_with_role
```

### Option 2: AWS (Full Production)

#### Prerequisites
- AWS Account
- AWS CLI configured
- Domain name (optional but recommended)

#### Services Needed
1. **EC2** or **ECS/Fargate** - Application
2. **RDS PostgreSQL** - Database  
3. **ElastiCache Redis** - Caching/Celery
4. **S3** - File storage
5. **ALB** - Load balancer
6. **Route 53** - DNS (if using custom domain)

#### AWS Deployment Steps

```bash
# 1. Create RDS PostgreSQL instance
aws rds create-db-instance \
    --db-instance-identifier django-fastapi-db \
    --db-instance-class db.t3.micro \
    --engine postgres \
    --engine-version 16.1 \
    --master-username dbadmin \
    --master-user-password <your-password> \
    --allocated-storage 20

# 2. Create ElastiCache Redis
aws elasticache create-cache-cluster \
    --cache-cluster-id django-fastapi-cache \
    --cache-node-type cache.t3.micro \
    --engine redis \
    --num-cache-nodes 1

#  3. Create S3 bucket
aws s3 mb s3://your-app-media-bucket

# 4. Deploy to ECS (use provided task definition)
# See AWS_DEPLOYMENT.md for detailed ECS setup
```

### Option 3: DigitalOcean

```bash
# 1. Create Droplet (Ubuntu 22.04)
# 2. SSH into droplet
ssh root@your-droplet-ip

# 3. Install Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sh get-docker.sh

# 4. Clone and deploy
git clone <your-repo> && cd django-fastapi-backend
cp .env.example .env
# Edit .env
docker-compose -f docker-compose.prod.yml up -d
```

### Option 4: Heroku

```bash
# 1. Install Heroku CLI
# 2. Login
heroku login

# 3. Create app
heroku create your-app-name

# 4. Add PostgreSQL
heroku addons:create heroku-postgresql:mini

# 5. Add Redis
heroku addons:create heroku-redis:mini

# 6. Set environment variables
heroku config:set SECRET_KEY=<your-secret>
heroku config:set DEBUG=False

# 7. Deploy
git push heroku main

# 8. Run migrations
heroku run python manage.py migrate

# 9. Create superuser
heroku run python manage.py create_superuser_with_role
```

## Environment Variables (Production)

### Critical Variables
```bash
# Security
SECRET_KEY=<generate-with-secrets.token_urlsafe(50)>
JWT_SECRET_KEY=<generate-with-secrets.token_urlsafe(50)>
DEBUG=False

# Hosts
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
CORS_ALLOWED_ORIGINS=https://yourdomain.com

# Database
DATABASE_URL=postgresql://user:pass@host:5432/dbname

# Redis
REDIS_URL=redis://host:6379/0

# Email (Using AWS SES example)
EMAIL_BACKEND=django_ses.SESBackend
AWS_SES_REGION_NAME=us-east-1

# Storage
USE_S3=True
AWS_STORAGE_BUCKET_NAME=your-bucket
AWS_S3_REGION_NAME=us-east-1

# Security
SECURE_SSL_REDIRECT=True
SECURE_HSTS_SECONDS=31536000
SESSION_COOKIE_SECURE=True
```

## Pre-Deployment Checklist

- [ ] Update `.env` with production values
- [ ] Set `DEBUG=False`
- [ ] Configure `ALLOWED_HOSTS`
- [ ] Set up real database (not SQLite)
- [ ] Configure Redis
- [ ] Set up S3 or equivalent
- [ ] Configure email backend  
- [ ] Set strong `SECRET_KEY` and `JWT_SECRET_KEY`
- [ ] Enable HTTPS/SSL
- [ ] Set up monitoring (Sentry)
- [ ] Configure backups
- [ ] Run security check: `python manage.py check --deploy`

## Post-Deployment

### Run Migrations
```bash
python manage.py migrate
```

### Collect Static Files
```bash
python manage.py collectstatic --noinput
```

### Create Superuser
```bash
python manage.py create_superuser_with_role
```

### Test Deployment
```bash
curl https://yourdomain.com/health/
curl https://yourdomain.com/api/v1/health
```

## Monitoring & Maintenance

### Sentry (Error Tracking)
Add to `.env`:
```bash
SENTRY_DSN=https://your-sentry-dsn@sentry.io/project-id
```

### Database Backups
```bash
# Automated daily backups
0 2 * * * /path/to/scripts/backup_db.sh
```

### SSL Certificate (Let's Encrypt)
```bash
# If using Nginx
sudo certbot --nginx -d yourdomain.com
```

## Scaling

### Horizontal Scaling (Multiple App Instances)
```bash
docker-compose -f docker-compose.prod.yml up --scale app=4 -d
```

### Celery Workers
```bash
docker-compose -f docker-compose.prod.yml up --scale celery_worker=5 -d
```

## Troubleshooting

### Check Logs
```bash
# Docker
docker-compose logs -f app

# Heroku
heroku logs --tail

# AWS ECS
aws logs tail /ecs/django-fastapi --follow
```

### Database Connection Issues
```bash
# Test connection
python manage.py dbshell
```

### Redis Connection Issues
```bash
# Test Redis
redis-cli -h your-redis-host ping
```

---

**For detailed platform-specific guides, see:**
- AWS_DEPLOYMENT.md (coming soon)
- GCP_DEPLOYMENT.md (coming soon)
- AZURE_DEPLOYMENT.md (coming soon)
