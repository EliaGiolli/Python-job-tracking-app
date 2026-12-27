from fastapi import FastAPI, Depends
# DB setup
from src.core.database import create_db_tables
# Routes
from src.routers import health_router
from src.routers import jobs_router
# Engine and connection to the database


# Register create_db_and_tables as a lifespan dependency on the app. 
# FastAPI calls it once at startup, before serving requests.
app = FastAPI(dependencies=[Depends(create_db_tables, scope="lifespan")])

# Jobs endpoints

app.include_router(health_router.router)
app.include_router(jobs_router.router)