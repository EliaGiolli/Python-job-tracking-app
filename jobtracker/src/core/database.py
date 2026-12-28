from sqlmodel import Session, create_engine, SQLModel
from typing import Annotated
from fastapi import Depends
import logging

# Uvicorn's logger: its messages are already shown in the terminal
logger = logging.getLogger("uvicorn.error")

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
    logger.info("Database ready: %s", sqlite_file_db_name)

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
