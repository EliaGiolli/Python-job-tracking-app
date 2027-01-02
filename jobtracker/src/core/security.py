# src/core/security.py
from datetime import UTC, datetime, timedelta
  
import jwt
from jwt.exceptions import InvalidTokenError
from pwdlib import PasswordHash
  
from src.core.config import settings
  
password_hash = PasswordHash.recommended()
DUMMY_HASH = password_hash.hash("dummypassword")
  
def get_password_hash(password: str) -> str:
    return password_hash.hash(password)
  
def verify_password(plain_password: str, hashed_password: str) -> bool:
    return password_hash.verify(plain_password, hashed_password)
  
def create_access_token(user_id: int) -> str:
    expire = datetime.now(UTC) + timedelta(minutes=settings.access_token_expire_minutes)
    payload = {"sub": str(user_id), "exp": expire}
    return jwt.encode(payload, settings.secret_key.get_secret_value(), algorithm=settings.algorithm)
  
def decode_access_token(token: str) -> int | None:
    """Return the user id, or None if the token is not valid or expired"""
    try:
        payload = jwt.decode(
            token,
            settings.secret_key.get_secret_value(),
            algorithms=[settings.algorithm],
            options={"require": ["sub", "exp"]},
        )
        return int(payload["sub"])
    except (InvalidTokenError, ValueError):
        return None