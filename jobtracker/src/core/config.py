# This file reads the values from the environment variables
from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict
  
class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore", env_ignore_empty=True)
  
    secret_key: SecretStr = Field(min_length=32)
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30

# One shared instance (singleton): the .env file is read only once, when the app starts
settings = Settings()