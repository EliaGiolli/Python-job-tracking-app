from typing import Annotated
  
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
  
from src.core.dependencies import SessionDep
from src.core.security import decode_access_token
from src.features.users import service as user_service
from src.features.users.models import User
  
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="users/token")
  
def get_current_user(session: SessionDep, token: Annotated[str, Depends(oauth2_scheme)]) -> User:
    user_id = decode_access_token(token)
    user = user_service.get_user(session, user_id) if user_id is not None else None
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return user
  
CurrentUser = Annotated[User, Depends(get_current_user)]