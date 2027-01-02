from fastapi import status, APIRouter
from src.features.health.models import HealthCheck

router = APIRouter(
    prefix="/health",
    tags=["health"]
)

@router.get('', status_code=status.HTTP_200_OK, response_model=HealthCheck)
async def health_check_route() -> HealthCheck: # the -> is the equivalent of ":" in TypeScript for the return type
    """This function returns a JSON payload with the status code"""
    return HealthCheck()
