# Online Payment System API

FastAPI-based payment system with service-repository architecture.

## Architecture

```
app/
├── api/              # API routes/endpoints
├── services/         # Business logic layer
├── repositories/     # Data access layer
├── models/           # SQLAlchemy models
├── schemas/          # Pydantic schemas
├── core/             # Core config, DB, security
└── main.py           # FastAPI application
```

## Features

- ✅ Service-Repository pattern
- ✅ SQLAlchemy + PostgreSQL
- ✅ JWT authentication middleware
- ✅ Dependency injection
- ✅ Health check endpoint
- ✅ Docker setup

## Quick Start

### Prerequisites

- Docker & Docker Compose
- Python 3.12+ (for local development)

### Run with Docker

```bash
# Copy environment file
cp .env.example .env

# Start services
docker-compose up --build

# API will be available at http://localhost:8000
```

### API Endpoints

- **Root:** `GET /` - Service info
- **Health:** `GET /api/v1/health` - Health check with DB status
- **Docs:** `GET /docs` - Interactive API documentation
- **ReDoc:** `GET /redoc` - Alternative API documentation

### Health Check Response

```json
{
  "status": "healthy",
  "service": "Online Payment System",
  "version": "0.1.0",
  "timestamp": "2026-02-08T16:44:00.000Z",
  "database": "healthy"
}
```

## Development

### Local Setup

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run database
docker-compose up db

# Run application
uvicorn app.main:app --reload
```

### Environment Variables

See `.env.example` for all configuration options.

### Database Migrations

```bash
# Generate migration
alembic revision --autogenerate -m "description"

# Apply migrations
alembic upgrade head
```

## Tech Stack

- **Framework:** FastAPI 0.109
- **Database:** PostgreSQL 16
- **ORM:** SQLAlchemy 2.0
- **Auth:** JWT (python-jose)
- **Validation:** Pydantic 2.5
- **Server:** Uvicorn

## Security

- JWT-based authentication
- Password hashing with bcrypt
- CORS configuration
- Environment-based secrets

## Testing

```bash
# Run tests
pytest

# With coverage
pytest --cov=app tests/
```

## License

Private - CoSX.ai
