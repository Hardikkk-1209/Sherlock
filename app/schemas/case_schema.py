"""
Pydantic schemas for request/response validation
"""

from datetime import datetime
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, Field


class CaseCreateSchema(BaseModel):
    """Schema for creating a new case"""

    title: str = Field(..., min_length=1, max_length=255, description="Case title")
    description: str = Field(..., min_length=1, description="Case description")
    status: str = Field(
        default="open",
        description="Case status (open, closed, in_progress)",
    )

    class Config:
        json_schema_extra = {
            "example": {
                "title": "Evidence Analysis - Case #001",
                "description": "Digital evidence analysis for fraud investigation",
                "status": "open",
            }
        }


class CaseUpdateSchema(BaseModel):
    """Schema for updating a case"""

    title: Optional[str] = Field(
        None, min_length=1, max_length=255, description="Case title"
    )
    description: Optional[str] = Field(None, description="Case description")
    status: Optional[str] = Field(None, description="Case status")

    class Config:
        json_schema_extra = {
            "example": {
                "status": "closed",
            }
        }


class CaseResponseSchema(BaseModel):
    """Schema for case response"""

    id: str = Field(..., description="Case ID (UUID)")
    title: str = Field(..., description="Case title")
    description: str = Field(..., description="Case description")
    status: str = Field(..., description="Case status")
    created_at: datetime = Field(..., description="Creation timestamp")

    class Config:
        json_schema_extra = {
            "example": {
                "id": "123e4567-e89b-12d3-a456-426614174000",
                "title": "Evidence Analysis - Case #001",
                "description": "Digital evidence analysis for fraud investigation",
                "status": "open",
                "created_at": "2026-06-21T12:00:00Z",
            }
        }


class CasesListResponseSchema(BaseModel):
    """Schema for list of cases"""

    data: list[CaseResponseSchema] = Field(..., description="List of cases")
    count: int = Field(..., description="Total count of cases")

    class Config:
        json_schema_extra = {
            "example": {
                "data": [
                    {
                        "id": "123e4567-e89b-12d3-a456-426614174000",
                        "title": "Evidence Analysis - Case #001",
                        "description": "Digital evidence analysis for fraud investigation",
                        "status": "open",
                        "created_at": "2026-06-21T12:00:00Z",
                    }
                ],
                "count": 1,
            }
        }


class ErrorResponseSchema(BaseModel):
    """Schema for error responses"""

    error: str = Field(..., description="Error message")
    detail: Optional[str] = Field(None, description="Error details")
    status_code: int = Field(..., description="HTTP status code")

    class Config:
        json_schema_extra = {
            "example": {
                "error": "Bad Request",
                "detail": "Invalid request parameters",
                "status_code": 400,
            }
        }


class HealthCheckResponseSchema(BaseModel):
    """Schema for health check response"""

    status: str = Field(..., description="Service status")
    message: str = Field(..., description="Status message")
    version: str = Field(..., description="API version")

    class Config:
        json_schema_extra = {
            "example": {
                "status": "healthy",
                "message": "Sherlock AI API is running",
                "version": "1.0.0",
            }
        }
