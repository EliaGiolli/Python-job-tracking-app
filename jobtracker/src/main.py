import os
import uvicorn
from fastapi import FastAPI, Depends, Request
from fastapi.responses import JSONResponse
# DB setup
from src.core.database import create_db_tables
# Features
from src.features.health.router import router as health_router
from src.features.jobs.router import router as jobs_router
from src.features.jobs.service import JobNotFoundError
from src.features.users.router import router as users_router
from src.features.users.service import UserAlreadyExistsError

# Register create_db_tables as a lifespan dependency on the app. 
# FastAPI calls it once at startup, before serving requests.
app = FastAPI(dependencies=[Depends(create_db_tables, scope="lifespan")])

@app.exception_handler(JobNotFoundError)
def job_not_found_handler(request: Request, exc:JobNotFoundError):
    return JSONResponse(status_code=404, content={ "detail": "Job not found" })

@app.exception_handler(UserAlreadyExistsError)
def user_already_exists_handler(request: Request, exc: UserAlreadyExistsError):
    return JSONResponse(status_code=409, content={"detail": "Username or email already registered"})


# Health, jobs and users endpoints
app.include_router(health_router)
app.include_router(jobs_router)
app.include_router(users_router)

def start():
    """Start the server, like app.listen() in Express"""
    # "or" also covers an empty PORT= in the .env file
    port = int(os.getenv("PORT") or 8000)
    uvicorn.run(
        "src.main:app", 
        host="127.0.0.1", 
        port=port, 
        reload=True
    )

# True only when this file is run directly, not when it is imported
if __name__ == '__main__':
    start()