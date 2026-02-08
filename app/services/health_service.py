"""Health check service."""
from datetime import datetime
from sqlalchemy.orm import Session
from sqlalchemy import text

from app.core.config import get_settings
from app.schemas.health import HealthResponse

settings = get_settings()


class HealthService:
    """Health check business logic."""
    
    def __init__(self, db: Session):
        self.db = db
    
    def check_health(self) -> HealthResponse:
        """Perform health check including database connectivity."""
        # Check database connection
        try:
            self.db.execute(text("SELECT 1"))
            db_status = "healthy"
        except Exception as e:
            db_status = f"unhealthy: {str(e)}"
        
        return HealthResponse(
            status="healthy" if db_status == "healthy" else "degraded",
            service=settings.app_name,
            version=settings.app_version,
            timestamp=datetime.utcnow(),
            database=db_status
        )
