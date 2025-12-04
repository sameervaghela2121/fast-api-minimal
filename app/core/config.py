"""Application configuration management.

This module handles environment-specific configuration loading, parsing, and management
for the application. It includes environment detection, .env file loading, and
configuration value parsing.
"""

import os
from enum import Enum
from typing import List, Optional, Union
from pathlib import Path

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings
from dotenv import load_dotenv


# Define environment types
class Environment(str, Enum):
    """Application environment types.

    Defines the possible environments the application can run in:
    development, staging, production, and test.
    """

    DEVELOPMENT = "development"
    STAGING = "staging"
    PRODUCTION = "production"
    TEST = "test"


# Determine environment
def get_environment() -> Environment:
    """Get the current environment.

    Returns:
        Environment: The current environment (development, staging, production, or test)
    """
    env = os.getenv("APP_ENV", "development").lower()
    try:
        return Environment(env)
    except ValueError:
        return Environment.DEVELOPMENT


# Load appropriate .env file based on environment
def load_env_file():
    """Load environment-specific .env file."""
    env = get_environment()
    print(f"Loading environment: {env}")
    base_dir = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))

    # Define env files in priority order
    env_files = [
        os.path.join(base_dir, f".env.{env.value}.local"),
        os.path.join(base_dir, f".env.{env.value}"),
        os.path.join(base_dir, ".env.local"),
        os.path.join(base_dir, ".env"),
    ]

    # Load the first env file that exists
    for env_file in env_files:
        if os.path.isfile(env_file):
            load_dotenv(dotenv_path=env_file)
            print(f"Loaded environment from {env_file}")
            return env_file

    # Fall back to default if no env file found
    return None


ENV_FILE = load_env_file()


class Settings(BaseSettings):
    """Application settings."""

    # Application
    PROJECT_NAME: str = Field(default="FastAPI LangGraph Template")
    VERSION: str = Field(default="1.0.0")
    DESCRIPTION: str = Field(default="A production-ready FastAPI template with LangGraph and Langfuse integration")
    ENVIRONMENT: Environment = Field(default_factory=get_environment)
    DEBUG: bool = Field(default=os.getenv("DEBUG", "false").lower() in ("true", "1", "t", "yes"))

    # API
    API_V1_STR: str = Field(default="/api/v1")

    # CORS
    ALLOWED_ORIGINS: Union[str, List[str]] = Field(default="*")

    @field_validator('ALLOWED_ORIGINS')
    @classmethod
    def parse_cors_origins(cls, v):
        """Parse CORS origins from string or list."""
        if isinstance(v, str):
            return [origin.strip() for origin in v.split(',') if origin.strip()]
        return v

    # LLM
    OPENAI_API_KEY: str = Field(default="")
    DEFAULT_LLM_MODEL: str = Field(default="gpt-5-mini")
    DEFAULT_LLM_TEMPERATURE: float = Field(default=0.2)
    MAX_TOKENS: int = Field(default=2000)
    MAX_LLM_CALL_RETRIES: int = Field(default=3)

    # Rate Limiting
    RATE_LIMIT_DEFAULT: str = Field(default="200 per day,50 per hour")
    RATE_LIMIT_CHAT: str = Field(default="30 per minute")
    RATE_LIMIT_CHAT_STREAM: str = Field(default="20 per minute")
    RATE_LIMIT_MESSAGES: str = Field(default="50 per minute")
    RATE_LIMIT_LOGIN: str = Field(default="20 per minute")
    RATE_LIMIT_REGISTER: str = Field(default="10 per hour")

    # Logging
    LOG_DIR: Path = Field(default=Path("logs"))
    LOG_LEVEL: str = Field(default="INFO")
    LOG_FORMAT: str = Field(default="json")  # "json" or "console"

    @property
    def RATE_LIMIT_ENDPOINTS(self) -> dict:
        """Rate limit configuration for endpoints."""
        return {
            "root": [self.RATE_LIMIT_DEFAULT],
            "health": [self.RATE_LIMIT_DEFAULT],
            "chat": [self.RATE_LIMIT_CHAT],
            "chat_stream": [self.RATE_LIMIT_CHAT_STREAM],
            "messages": [self.RATE_LIMIT_MESSAGES],
            "login": [self.RATE_LIMIT_LOGIN],
            "register": [self.RATE_LIMIT_REGISTER],
        }

    class Config:
        """Pydantic config."""
        env_file = ".env"
        case_sensitive = True
        extra = "ignore"  # Allow extra environment variables


# Create settings instance
settings = Settings()
