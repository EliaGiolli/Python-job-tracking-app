from typing import Annotated
  
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
  
from src.core.dependencies import SessionDep
from src.core.security import create_access_token
from src.features.users import service as user_service
from src.features.users.dependencies import CurrentUser
from src.features.users.models import Token, UserCreate, UserPublic
  
router = APIRouter(
    prefix="/users",
    tags=["users"]
)
  
@router.post('/', status_code=status.HTTP_201_CREATED, response_model=UserPublic)
def create_user(session: SessionDep, user: UserCreate):
    return user_service.create(session, user)
  
@router.post('/token')
def login(session: SessionDep, form_data: Annotated[OAuth2PasswordRequestForm, Depends()]) -> Token:
    user = user_service.authenticate(session, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return Token(access_token=create_access_token(user.id))
  
@router.get('/me', response_model=UserPublic)
def get_me(current_user: CurrentUser):
    return current_user