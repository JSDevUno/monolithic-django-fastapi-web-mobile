# ============================================================================
# Dockerfile - Multi-Stage Build
#  ============================================================================
# Stage 1: Builder (Build dependencies)
# Stage 2: Development (With dev dependencies)
# Stage 3: Production (Minimal, production-ready)
# ============================================================================

# ============================================================================
# Base Stage - Common dependencies
# ============================================================================
FROM python:3.11-slim as base

# Set environment variables
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    postgresql-client \
    libpq-dev \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Create app directory
WORKDIR /app

# ============================================================================
# Development Stage
# ============================================================================
FROM base as development

# Install development dependencies
COPY requirements/base.txt requirements/development.txt /app/requirements/
RUN pip install -r requirements/development.txt

# Copy application code
COPY . /app/

# Create non-root user
RUN useradd -m -u 1000 appuser && \
    chown -R appuser:appuser /app

USER appuser

# Expose port
EXPOSE 8000

# Run migrations and start server
CMD ["sh", "-c", "python manage.py migrate && python manage.py runserver 0.0.0.0:8000"]

# ============================================================================
# Production Stage
# ============================================================================
FROM base as production

# Install production dependencies only
COPY requirements/base.txt requirements/production.txt /app/requirements/
RUN pip install -r requirements/production.txt

# Copy application code
COPY . /app/

# Create non-root user
RUN useradd -m -u 1000 appuser && \
    chown -R appuser:appuser /app

# Collect static files
RUN python manage.py collectstatic --noinput

USER appuser

# Expose port
EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=40s --retries=3 \
    CMD curl -f http://localhost:8000/health/ || exit 1

# Run with gunicorn + uvicorn workers
CMD ["gunicorn", "config.asgi:application", \
     "--bind", "0.0.0.0:8000", \
     "--workers", "4", \
     "--worker-class", "uvicorn.workers.UvicornWorker", \
     "--access-logfile", "-", \
     "--error-logfile", "-"]
