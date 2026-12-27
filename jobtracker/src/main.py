from fastapi import FastAPI, status, Depends, Query, HTTPException
from pydantic import BaseModel
from typing import Annotated, Literal
from sqlmodel import Field, Session, SQLModel, create_engine, select
from sqlalchemy import String

# Models
class HealthCheck(BaseModel):
    """Pydantic defines the response status code for the health check"""
    status_code: str = 'OK'

type WorkModeType = Literal['onsite', 'hybrid', 'remote'] # Literal[] is quite the same as an Union Type
type JobSource = Literal['LinkedIn', 'Indeed', 'other']
type JobStatus = Literal['saved', 'applied', 'interview', 'offer', 'rejected']
# SQLmodel class for the "Job" table

class JobBase(SQLModel):
    job_title: str = Field(index=True)
    company: str = Field(index=True)
    city: str = Field(index=True)
    applied_at: None | str = Field(index=True, default=None)
    # "sa_type is mandatory here" because otherwise SQLmodel would complain with a TypeError
    mode: WorkModeType = Field(sa_type=String, index=True) 
    source: JobSource = Field(sa_type=String, index=True)
    status: JobStatus = Field(sa_type=String, index=True)

# without "table=true" SQLModel classes are Pydantic models that validates incoming data
class JobCreate(JobBase):
    pass

class Job(JobBase, table=True):
    id: int | None = Field(default=None, primary_key=True)

class JobUpdate(JobBase):
    """
    Every field here is optional because the user can choose whichever value to update
    So the default value is None 
    """
    job_title: str | None = Field(index=True, default=None)
    company: str | None = Field(index=True, default=None)
    city: str | None = Field(index=True, default=None)
    applied_at: None | str = Field(index=True, default=None)
    mode: WorkModeType | None = Field(sa_type=String, index=True, default=None) 
    source: JobSource | None = Field(sa_type=String, index=True, default=None)
    status: JobStatus | None = Field(sa_type=String, index=True, default=None)


# Engine and connection to the database
# A SQLModel engine is what holds the connections to the database.
sqlite_file_db_name = "database.db"
sqlite_url = f"sqlite:///{sqlite_file_db_name}"

# check_same_thread=False allows FastAPI to use the same SQLite database in different threads. 
# This is necessary as one single request could use more than one thread (for example in dependencies).
connect_args = {"check_same_thread": False}
engine = create_engine(sqlite_url, connect_args=connect_args)

# Creating the database tables
def create_db_tables():
    SQLModel.metadata.create_all(engine)

# Session
# Session stores the objects in memory and keeps track of any changes needed in the data, 
# then it uses the engine to communicate with the database.

def get_session():
    with Session(engine) as session:
        # yield returns one value at a time and pauses the function. 
        # When called again, the function resumes execution from where it was paused.
        yield session

# Annotated simplifies the rest of the code that will use this dependency      
SessionDep = Annotated[Session, Depends(get_session)]

# Register create_db_and_tables as a lifespan dependency on the app. 
# FastAPI calls it once at startup, before serving requests.
app = FastAPI(dependencies=[Depends(create_db_tables, scope="lifespan")])


@app.get('/health', status_code=status.HTTP_200_OK, response_model=HealthCheck)
def health_check_route() -> HealthCheck: # the -> is the equivalent of ":" in TypeScript for the return type
    """This function returns a JSON payload with the status code"""
    return HealthCheck()

# Jobs endpoints

@app.post('/jobs/')
def create_job(job: JobCreate, session:SessionDep) -> Job:
    validated_job = Job.model_validate(job)
    session.add(validated_job)
    session.commit()
    session.refresh(validated_job)
    return validated_job

@app.get('/jobs/')
def get_all_jobs(
    session: SessionDep, 
    offset: int = 0, 
    limit: Annotated[int, Query(le=10)] = 10
) -> list[Job]:
    jobs = session.exec(
        select(Job)
        .offset(offset)
        .limit(limit)
    ).all()
    return jobs

@app.get('/jobs/{job_id}')
def get_one_job(session:SessionDep, job_id: int) -> Job:
    job = session.get(Job, job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return job

@app.delete('/jobs/{job_id}')
def delete_job(job_id:int, session:SessionDep) -> Job:
    job = session.get(Job, job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    session.delete(job)
    session.commit()
    return { "ok": True }


@app.patch('/job/{job_id}', response_model=JobCreate)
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