from dotenv import load_dotenv
from pydantic import Field, field_validator
from pydantic.types import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

load_dotenv()


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    NVIDIA_API_KEY: SecretStr = Field(default=SecretStr(""))

    @field_validator("NVIDIA_API_KEY", mode="before")
    @classmethod
    def validate_nvidia_api_key(cls, v: str):
        if not v:
            raise ValueError("No nvidia api key set.")
        return v

    COLLECTION_NAME: str = Field(default="monopoly")
