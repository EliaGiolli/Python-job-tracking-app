from sqlmodel import Session
from typing import Annotated
from fastapi import Depends
from src.core.database import engine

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