# OPS-8 Testing Guide

## What Was Implemented

✅ Multi-stage Dockerfile with `dev` and `prod` targets  
✅ Hot reload enabled for development  
✅ docker-compose.yml for development environment  
✅ docker-compose.prod.yml for production environment  
✅ Makefile for convenient commands  
✅ Comprehensive documentation (README.Docker.md)  
✅ .dockerignore for optimized builds  

## Testing Steps

### 1. Build Development Image

```bash
docker compose build
```

**Expected:**
- Build completes successfully
- Uses `dev` target from Dockerfile
- Installs all dev dependencies
- Image size: ~500-700MB

### 2. Start Development Environment

```bash
docker compose up
```

**Expected:**
- PostgreSQL container starts and becomes healthy
- FastAPI container starts after DB health check
- API accessible at http://localhost:8000
- Uvicorn running with `--reload` flag
- Logs show: "Uvicorn running on http://0.0.0.0:8000"

### 3. Test Hot Reload

```bash
# In another terminal, modify a file
echo "# test change" >> app/main.py

# Watch the logs
docker compose logs -f web
```

**Expected:**
- Uvicorn detects file change
- Auto-restarts the server
- Logs show: "Detected file change"
- No manual restart needed

### 4. Test API Endpoints

```bash
# Root endpoint
curl http://localhost:8000/

# Health check
curl http://localhost:8000/api/v1/health

# Interactive docs
open http://localhost:8000/docs
```

**Expected responses:**
```json
// Root
{
  "service": "Online Payment System",
  "version": "0.1.0",
  "status": "running"
}

// Health
{
  "status": "healthy",
  "service": "Online Payment System",
  "version": "0.1.0",
  "timestamp": "2026-02-09T...",
  "database": "healthy"
}
```

### 5. Build Production Image

```bash
docker compose -f docker-compose.prod.yml build
```

**Expected:**
- Multi-stage build completes
- Only production dependencies included
- Non-root user created
- Smaller image size than dev: ~300-400MB

### 6. Start Production Environment

```bash
# Set required secrets
export DB_PASSWORD="secure-password-123"
export JWT_SECRET_KEY="super-secret-jwt-key-change-me"

# Start
docker compose -f docker-compose.prod.yml up
```

**Expected:**
- PostgreSQL starts with custom password
- FastAPI runs with 4 uvicorn workers
- No --reload flag (production mode)
- Health checks active
- Resource limits applied

### 7. Verify Production Security

```bash
# Check running user (should be appuser, not root)
docker compose -f docker-compose.prod.yml exec web whoami

# Check health endpoint
docker compose -f docker-compose.prod.yml exec web curl -f http://localhost:8000/api/v1/health
```

**Expected:**
- User: `appuser` (UID 1000)
- Health check passes

### 8. Test Resource Limits (Production)

```bash
# Check container stats
docker stats payment_api_prod
```

**Expected:**
- CPU limit: 2 cores
- Memory limit: 1GB
- Container respects limits

### 9. Clean Up

```bash
# Stop dev
docker compose down

# Stop prod
docker compose -f docker-compose.prod.yml down

# Remove volumes
docker compose down -v
docker compose -f docker-compose.prod.yml down -v
```

## Verification Checklist

- [ ] Dev container builds successfully
- [ ] Prod container builds successfully
- [ ] Hot reload works in dev (file changes trigger restart)
- [ ] API endpoints respond correctly
- [ ] Database connection works
- [ ] Health checks pass
- [ ] Production runs as non-root user
- [ ] Resource limits applied in production
- [ ] No dev dependencies in production image
- [ ] Interactive docs accessible (/docs)

## Common Issues

### Port already in use
```bash
# Find process using port 8000
lsof -i :8000
# Kill it or change port in docker-compose
```

### Database connection failed
```bash
# Wait for health check
docker compose ps
# Should show db as "healthy"
```

### Hot reload not working
```bash
# Ensure volume is mounted
docker compose config | grep -A 3 volumes
# Should see ./app:/app/app
```

## Performance Comparison

| Metric | Development | Production |
|--------|-------------|------------|
| Image Size | ~500-700MB | ~300-400MB |
| Build Time | ~2-3 min | ~3-5 min |
| Startup Time | ~5-10s | ~10-15s |
| Hot Reload | ✅ Enabled | ❌ Disabled |
| Workers | 1 | 4 |
| User | root | appuser |
| Health Check | ✅ | ✅ |
| Resource Limits | ❌ | ✅ |

## Notes

- Development: Optimized for DX (developer experience)
- Production: Optimized for security, performance, resource efficiency
- Both use same codebase, different runtime configs
- Hot reload requires volume mount (dev only)
