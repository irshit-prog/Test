# Docker Setup Guide

This project uses multi-stage Docker builds with separate configurations for development and production environments.

## Quick Start

### Development Environment

```bash
# Copy environment file
cp .env.example .env

# Build and start development containers
docker compose up --build

# Or run in background
docker compose up -d --build

# View logs
docker compose logs -f web
```

**Features:**
- ✅ Hot reload enabled (code changes auto-restart)
- ✅ Source code mounted as volume
- ✅ Debug tools included
- ✅ PostgreSQL database
- ✅ API available at http://localhost:8000

### Production Environment

```bash
# Set production secrets
export DB_PASSWORD="your-secure-password"
export JWT_SECRET_KEY="your-jwt-secret-key"

# Build and start production containers
docker compose -f docker-compose.prod.yml up --build -d

# View logs
docker compose -f docker-compose.prod.yml logs -f
```

**Features:**
- ✅ Optimized multi-stage build
- ✅ Non-root user security
- ✅ Health checks
- ✅ Resource limits
- ✅ Production ASGI server (4 workers)

## Docker Targets

The `Dockerfile` uses multi-stage builds with the following targets:

### `dev` (Development)
- Full development dependencies
- Hot reload with uvicorn
- Debugging tools (ipython, pytest)
- Code quality tools (black, ruff)
- Source code mounted as volume

### `prod` (Production)
- Minimal image size
- No dev dependencies
- Non-root user
- Health checks
- Multiple uvicorn workers
- Optimized for performance

## Commands

### Development

```bash
# Start services
docker compose up

# Rebuild after dependency changes
docker compose up --build

# Stop services
docker compose down

# Remove volumes (reset database)
docker compose down -v

# Execute commands in container
docker compose exec web bash
docker compose exec web python -m pytest

# View database
docker compose exec db psql -U postgres -d payment_system
```

### Production

```bash
# Start
docker compose -f docker-compose.prod.yml up -d

# Stop
docker compose -f docker-compose.prod.yml down

# Logs
docker compose -f docker-compose.prod.yml logs -f web

# Health check
curl http://localhost:8000/api/v1/health
```

## Environment Variables

### Required (Production)
- `DB_PASSWORD` - PostgreSQL password
- `JWT_SECRET_KEY` - JWT signing secret

### Optional
See `.env.example` for all available configuration options.

## Port Mapping

- `8000` - FastAPI application
- `5432` - PostgreSQL database

## Volumes

### Development
- `./app:/app/app` - Source code (hot reload)
- `./.env:/app/.env` - Environment config
- `postgres_data_dev` - Database persistence

### Production
- `./.env:/app/.env:ro` - Environment config (read-only)
- `postgres_data_prod` - Database persistence

## Health Checks

**Web Service:**
- Endpoint: `GET /api/v1/health`
- Interval: 30s
- Timeout: 10s

**Database:**
- Command: `pg_isready -U postgres`
- Interval: 5s/10s (dev/prod)
- Timeout: 5s

## Resource Limits (Production)

**Web:**
- CPU: 0.5-2 cores
- Memory: 512MB-1GB

**Database:**
- CPU: Up to 1 core
- Memory: Up to 512MB

## Troubleshooting

### Container won't start
```bash
# Check logs
docker compose logs web

# Rebuild from scratch
docker compose down -v
docker compose up --build
```

### Database connection failed
```bash
# Wait for database health check
docker compose ps

# Check database logs
docker compose logs db
```

### Hot reload not working
```bash
# Ensure volume is mounted
docker compose config | grep volumes -A 5

# Restart container
docker compose restart web
```

## Security Notes

### Development
- Uses default credentials (fine for local dev)
- Debug mode enabled
- Runs as root user

### Production
- ⚠️ Always change `DB_PASSWORD` and `JWT_SECRET_KEY`
- Runs as non-root user (UID 1000)
- Read-only environment file mount
- Resource limits applied
- Health checks enabled
