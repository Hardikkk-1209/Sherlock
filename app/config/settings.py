"""
Application Settings and Configuration
"""

from pathlib import Path
from typing import Optional

from dotenv import load_dotenv
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings loaded from environment variables"""

    # API Configuration
    API_TITLE: str = "Sherlock AI API"
    API_VERSION: str = "1.0.0"
    API_DESCRIPTION: str = "AI-Powered Digital Evidence & Investigation Automation Platform"

    # Environment
    ENVIRONMENT: str = "development"

    # Supabase Configuration
    SUPABASE_URL: Optional[str] = None
    SUPABASE_KEY: Optional[str] = None

    # CORS Configuration
    CORS_ORIGINS: list = ["http://localhost", "http://localhost:3000", "http://localhost:8000"]
    CORS_ALLOW_CREDENTIALS: bool = True
    CORS_ALLOW_METHODS: list = ["*"]
    CORS_ALLOW_HEADERS: list = ["*"]

    # API Settings
    API_PREFIX: str = "/api/v1"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = True

        # Load .env from backend directory
        @classmethod
        def settings_customise_sources(
            cls,
            settings_cls,
            init_settings,
            env_settings,
            dotenv_settings,
            file_secret_settings,
        ):
            # Load from .env in backend directory
            backend_dir = Path(__file__).parent.parent.parent
            env_path = backend_dir / ".env"
            if env_path.exists():
                load_dotenv(env_path)

            return (
                init_settings,
                env_settings,
                dotenv_settings,
                file_secret_settings,
            )


# Global settings instance
settings = Settings()
