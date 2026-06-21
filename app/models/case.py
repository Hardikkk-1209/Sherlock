"""
Case Database Model
Represents the structure of cases in Supabase
"""

from datetime import datetime
from typing import Optional
from uuid import UUID


class CaseModel:
    """Case model for database operations"""

    def __init__(
        self,
        id: str,
        title: str,
        description: str,
        status: str,
        created_at: datetime,
    ):
        self.id = id
        self.title = title
        self.description = description
        self.status = status
        self.created_at = created_at

    def to_dict(self) -> dict:
        """Convert model to dictionary"""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "status": self.status,
            "created_at": self.created_at.isoformat() if isinstance(self.created_at, datetime) else self.created_at,
        }

    @staticmethod
    def from_dict(data: dict) -> "CaseModel":
        """Create model from dictionary"""
        return CaseModel(
            id=data.get("id"),
            title=data.get("title"),
            description=data.get("description"),
            status=data.get("status"),
            created_at=data.get("created_at"),
        )
