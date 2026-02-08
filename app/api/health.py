"""Health check API endpoints."""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.services.health_service import HealthService
from app.schemas.health import HealthResponse

router = APIRouter(prefix="/health", tags=["health"])


@router.get("", response_model=HealthResponse)
def health_check(db: Session = Depends(get_db)) -> HealthResponse:
    """
    Health check endpoint.
    
    Checks:
    - API service status
    - Database connectivity
    
    Returns service health status with timestamp.
    """
    service = HealthService(db)
    return service.check_health()
