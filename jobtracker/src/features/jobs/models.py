from typing import Literal, Any
from sqlmodel import SQLModel, Field
from sqlalchemy import String
from pydantic import field_validator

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
    # The owner comes from the token. It is not in JobCreate, so the client can't choose it
    user_id: int = Field(foreign_key="user.id", index=True)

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

    @field_validator('job_title', 'company', 'city', 'mode', 'source', 'status', mode='before')
    @classmethod
    def reject_null_fields(cls, value: Any):
        """ 
            This validator handles the case in which the client sends wrong data 
            For example: if the client sends { city: null }, the db raises a 500 error which is incorrect
            I want to address this and output an error message
        """
        if value is None:
            raise ValueError("The field cannot be null")
        return value