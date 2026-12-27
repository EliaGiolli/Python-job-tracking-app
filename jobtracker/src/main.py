from fastapi import FastAPI, Depends, Request
from fastapi.responses import JSONResponse
# DB setup
from src.core.database import create_db_tables
# Routes
from src.routers import health_router
from src.routers import jobs_router
# Services
from src.services.job_service import JobNotFoundError
# Engine and connection to the database


# Register create_db_and_tables as a lifespan dependency on the app. 
# FastAPI calls it once at startup, before serving requests.
app = FastAPI(dependencies=[Depends(create_db_tables, scope="lifespan")])

@app.exception_handler(JobNotFoundError)
def job_not_found_handler(request: Request, exc:JobNotFoundError):
    return JSONResponse(status_code=404, content={ "detail": "Job not found" })

# Jobs endpoints
app.include_router(health_router.router)
app.include_router(jobs_router.router)