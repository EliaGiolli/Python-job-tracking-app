from fastapi import APIRouter, status, Query
from typing import Annotated
from src.core.dependencies import SessionDep
from src.features.jobs.models import Job, JobCreate, JobUpdate
from src.features.jobs import service as job_service
from src.features.users.dependencies import CurrentUser

router = APIRouter(
    prefix="/jobs",
    tags=["jobs"]
)

# CurrentUser makes every endpoint private: without a valid token the function does not run

@router.post('/', status_code=status.HTTP_201_CREATED)
def create_job(session:SessionDep, current_user:CurrentUser, job: JobCreate) -> Job:
    return job_service.create(session, current_user.id, job)

@router.get('/', status_code=status.HTTP_200_OK)
def get_all_jobs(
    session: SessionDep, 
    current_user: CurrentUser,
    offset: Annotated[int, Query(ge=0)] = 0, 
    limit: Annotated[int, Query(ge=1, le=10)] = 10
) -> list[Job]:
    return job_service.get_all(session, current_user.id, offset, limit)

@router.get('/{job_id}', status_code=status.HTTP_200_OK)
def get_one_job(session:SessionDep, current_user:CurrentUser, job_id: int) -> Job:
    return job_service.get_job(session, current_user.id, job_id)

@router.delete('/{job_id}', status_code=status.HTTP_204_NO_CONTENT)
def delete_job(session:SessionDep, current_user:CurrentUser, job_id:int) -> None:
   return job_service.delete(session, current_user.id, job_id)


@router.patch('/{job_id}', status_code=status.HTTP_200_OK)
def update_job(session:SessionDep, current_user:CurrentUser, job_id:int, job:JobUpdate) -> Job:
   return job_service.update(session, current_user.id, job_id, job)