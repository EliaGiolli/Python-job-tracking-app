from sqlmodel import Session,select
from typing import List
from src.features.jobs.models import Job, JobCreate, JobUpdate

class JobNotFoundError(Exception):
    pass

# The functions are synchronous because session is synchronous

def get_job(session:Session, job_id:int) -> Job:
    job = session.get(Job, job_id)
    if not job:
        raise JobNotFoundError()
    return job


def get_all(session: Session, offset: int, limit: int ) -> List[Job]:
    jobs = session.exec(
        select(Job)
        .offset(offset)
        .limit(limit)
    ).all()
    return jobs


def create(session:Session ,job: JobCreate) -> Job:
    validated_job = Job.model_validate(job)
    session.add(validated_job)
    session.commit()
    session.refresh(validated_job)
    return validated_job


def delete(session:Session, job_id:int) -> None:
    """ 
        The function deletes a job and sends a status code of 204.
        It doesn't return anything
    """
    job = session.get(Job, job_id)
    if not job:
        raise JobNotFoundError()
    session.delete(job)
    session.commit()


def update(session:Session, job_id:int, job:JobUpdate) -> Job:
    """ 
        we get a dict with all the data sent by the client, only the data sent by the client, 
        excluding any values that would be there just for being the default values.
    """
    job_db = session.get(Job, job_id)
    if not job_db:
        raise JobNotFoundError()
    # exclude_unset excludes value that have not been explicitly set
    job_data = job.model_dump(exclude_unset=True)
    job_db.sqlmodel_update(job_data)
    session.add(job_db)
    session.commit()
    session.refresh(job_db)
    return job_db