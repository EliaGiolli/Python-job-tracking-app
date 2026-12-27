from fastapi import Query, HTTPException, APIRouter, status
from src.core.database import SessionDep
from src.models.job import Job, JobCreate, JobUpdate
from typing import Annotated
from sqlmodel import select

router = APIRouter(
    prefix="/jobs",
    tags=["jobs"]
)

@router.post('/', status_code=status.HTTP_201_CREATED)
def create_job(job: JobCreate, session:SessionDep) -> Job:
    validated_job = Job.model_validate(job)
    session.add(validated_job)
    session.commit()
    session.refresh(validated_job)
    return validated_job

@router.get('/', status_code=status.HTTP_200_OK)
def get_all_jobs(
    session: SessionDep, 
    offset: Annotated[int, Query(ge=0)] = 0, 
    limit: Annotated[int, Query(ge=1, le=10)] = 10
) -> list[Job]:
    jobs = session.exec(
        select(Job)
        .offset(offset)
        .limit(limit)
    ).all()
    return jobs

@router.get('/{job_id}', status_code=status.HTTP_200_OK)
def get_one_job(session:SessionDep, job_id: int) -> Job:
    job = session.get(Job, job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return job

@router.delete('/{job_id}', status_code=status.HTTP_204_NO_CONTENT)
def delete_job(job_id:int, session:SessionDep) -> None:
    """ 
        The function deletes a job and sends a status code of 204.
        It doesn't return anything
    """
    job = session.get(Job, job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    session.delete(job)
    session.commit()


@router.patch('/{job_id}', status_code=status.HTTP_200_OK)
def update_job(job_id:int, session:SessionDep, job:JobUpdate) -> Job:
    """ 
        we get a dict with all the data sent by the client, only the data sent by the client, 
        excluding any values that would be there just for being the default values.
    """
    job_db = session.get(Job, job_id)
    if not job_db:
        raise HTTPException(status_code=404, detail="Job not found")
    # exclude_unset excludes value that have not been explicitly set
    job_data = job.model_dump(exclude_unset=True)
    job_db.sqlmodel_update(job_data)
    session.add(job_db)
    session.commit()
    session.refresh(job_db)
    return job_db