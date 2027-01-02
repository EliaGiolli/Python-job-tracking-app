from sqlalchemy.exc import IntegrityError
from sqlmodel import Session, select
  
from src.core.security import DUMMY_HASH, get_password_hash, verify_password
from src.features.users.models import User, UserCreate
  
class UserAlreadyExistsError(Exception):
    pass
  
def get_user(session: Session, user_id: int) -> User | None:
    return session.get(User, user_id)
  
def create(session: Session, user: UserCreate) -> User:
    hashed_password = get_password_hash(user.password)
    user_db = User.model_validate(user, update={"hashed_password": hashed_password})
    session.add(user_db)
    try:
        session.commit()
    except IntegrityError:
        session.rollback()
        raise UserAlreadyExistsError()
    session.refresh(user_db)
    return user_db
  
def authenticate(session: Session, username: str, password: str) -> User | None:
    user = session.exec(select(User).where(User.username == username)).first()
    if not user:
        verify_password(password, DUMMY_HASH)
        return None
    if not verify_password(password, user.hashed_password):
        return None
    return user