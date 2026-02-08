"""Health check schemas."""
from pydantic import BaseModel
from datetime import datetime


class HealthResponse(BaseModel):
    """Health check response schema."""
    status: str
    service: str
    version: str
    timestamp: datetime
    database: str
