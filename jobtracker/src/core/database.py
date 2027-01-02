from sqlmodel import create_engine, SQLModel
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

