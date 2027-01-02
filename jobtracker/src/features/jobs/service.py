from sqlmodel import Session,select
from typing import List
from src.features.jobs.models import Job, JobCreate, JobUpdate

class JobNotFoundError(Exception):
    pass

# The functions are synchronous because session is synchronous
# Every function receives user_id, so a user can only reach their own jobs

def get_job(session:Session, user_id:int, job_id:int) -> Job:
    """ 
        A job owned by another user gives the same error as a missing one,
        so nobody can find out which ids exist
    """
    job = session.exec(
        select(Job).where(Job.id == job_id, Job.user_id == user_id)
    ).first()
    if not job:
        raise JobNotFoundError()
    return job


def get_all(session: Session, user_id: int, offset: int, limit: int ) -> List[Job]:
    jobs = session.exec(
        select(Job)
        .where(Job.user_id == user_id)
        .offset(offset)
        .limit(limit)
    ).all()
    return jobs


def create(session:Session, user_id:int, job: JobCreate) -> Job:
    validated_job = Job.model_validate(job, update={"user_id": user_id})
    session.add(validated_job)
    session.commit()
    session.refresh(validated_job)
    return validated_job


def delete(session:Session, user_id:int, job_id:int) -> None:
    """ 
        The function deletes a job and sends a status code of 204.
        It doesn't return anything
    """
    job = get_job(session, user_id, job_id)
    session.delete(job)
    session.commit()


def update(session:Session, user_id:int, job_id:int, job:JobUpdate) -> Job:
    """ 
        we get a dict with all the data sent by the client, only the data sent by the client, 
        excluding any values that would be there just for being the default values.
    """
    job_db = get_job(session, user_id, job_id)
    # exclude_unset excludes value that have not been explicitly set
    job_data = job.model_dump(exclude_unset=True)
    job_db.sqlmodel_update(job_data)
    session.add(job_db)
    session.commit()
    session.refresh(job_db)
    return job_db