"""
Supabase Database Connection Configuration
Handles all database initialization and client setup
"""

import os
import sys
from pathlib import Path
from typing import Optional

try:
    from supabase import create_client, Client
    from dotenv import load_dotenv
except ImportError as e:
    raise ImportError(f"Required package not installed: {e}")


class DatabaseConfig:
    """Database configuration singleton"""

    _instance: Optional["DatabaseConfig"] = None
    _client: Optional[Client] = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialize()
        return cls._instance

    def _initialize(self):
        """Initialize database configuration"""
        self._load_environment()
        self._init_supabase_client()

    @staticmethod
    def _load_environment():
        """Load environment variables from .env file"""
        # Get the backend directory (parent of app directory)
        backend_dir = Path(__file__).parent.parent.parent
        env_path = backend_dir / ".env"

        if env_path.exists():
            load_dotenv(env_path)
        else:
            # Try loading from current working directory
            load_dotenv()

    def _init_supabase_client(self):
        """Initialize Supabase client with credentials from .env"""
        supabase_url = os.getenv("SUPABASE_URL")
        supabase_key = os.getenv("SUPABASE_KEY")

        if not supabase_url or not supabase_key:
            raise ValueError(
                "SUPABASE_URL and SUPABASE_KEY must be set in .env file"
            )

        try:
            self._client = create_client(supabase_url, supabase_key)
        except Exception as e:
            raise RuntimeError(f"Failed to initialize Supabase client: {e}")

    @property
    def client(self) -> Client:
        """Get Supabase client"""
        if self._client is None:
            raise RuntimeError("Database client not initialized")
        return self._client

    def get_connection(self) -> Client:
        """Get database connection"""
        return self.client


# Global database instance
db_config = DatabaseConfig()


def get_db() -> Client:
    """Dependency injection function for database client"""
    return db_config.get_connection()