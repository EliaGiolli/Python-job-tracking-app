from pydantic import BaseModel

class HealthCheck(BaseModel):
    """Pydantic defines the response status code for the health check"""
    status_code: str = 'OK'