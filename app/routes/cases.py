"""
Case Routes
REST API endpoints for case management
"""

from typing import Optional

from fastapi import APIRouter, HTTPException, Query, status

from app.schemas.case_schema import (
    CaseCreateSchema,
    CaseResponseSchema,
    CasesListResponseSchema,
    CaseUpdateSchema,
    ErrorResponseSchema,
)
from app.services.case_service import CaseService

router = APIRouter(prefix="/cases", tags=["cases"])


@router.get(
    "",
    response_model=CasesListResponseSchema,
    summary="Get all cases",
    description="Retrieve all cases with pagination support",
)
async def get_all_cases(
    limit: int = Query(100, ge=1, le=1000, description="Number of cases to return"),
    offset: int = Query(0, ge=0, description="Pagination offset"),
):
    """
    Get all cases with optional pagination.

    **Parameters:**
    - `limit`: Number of cases to return (1-1000, default: 100)
    - `offset`: Pagination offset (default: 0)

    **Returns:**
    - List of cases with total count
    """
    try:
        result = CaseService.get_all_cases(limit=limit, offset=offset)
        return CasesListResponseSchema(
            data=result["data"],
            count=result["count"],
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e),
        )


@router.get(
    "/{case_id}",
    response_model=CaseResponseSchema,
    summary="Get a specific case",
    description="Retrieve a case by its ID",
)
async def get_case(case_id: str):
    """
    Get a specific case by ID.

    **Parameters:**
    - `case_id`: The UUID of the case to retrieve

    **Returns:**
    - Case details if found

    **Raises:**
    - 404: Case not found
    """
    try:
        case = CaseService.get_case(case_id)
        if not case:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Case with ID {case_id} not found",
            )
        return case
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e),
        )


@router.post(
    "",
    response_model=CaseResponseSchema,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new case",
    description="Create a new investigation case",
)
async def create_case(case_data: CaseCreateSchema):
    """
    Create a new case.

    **Request Body:**
    - `title`: Case title (required)
    - `description`: Case description (required)
    - `status`: Case status - open, closed, in_progress (default: open)

    **Returns:**
    - Created case with ID and timestamp

    **Raises:**
    - 400: Invalid request data
    - 500: Database error
    """
    try:
        created_case = CaseService.create_case(case_data)
        return created_case
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e),
        )


@router.put(
    "/{case_id}",
    response_model=CaseResponseSchema,
    summary="Update a case",
    description="Update an existing case",
)
async def update_case(case_id: str, case_data: CaseUpdateSchema):
    """
    Update a case.

    **Parameters:**
    - `case_id`: The UUID of the case to update

    **Request Body:**
    - `title`: New case title (optional)
    - `description`: New case description (optional)
    - `status`: New case status (optional)

    **Returns:**
    - Updated case details

    **Raises:**
    - 404: Case not found
    - 500: Database error
    """
    try:
        updated_case = CaseService.update_case(case_id, case_data)
        if not updated_case:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Case with ID {case_id} not found",
            )
        return updated_case
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e),
        )


@router.delete(
    "/{case_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete a case",
    description="Delete an existing case",
)
async def delete_case(case_id: str):
    """
    Delete a case.

    **Parameters:**
    - `case_id`: The UUID of the case to delete

    **Returns:**
    - No content on success

    **Raises:**
    - 404: Case not found
    - 500: Database error
    """
    try:
        deleted = CaseService.delete_case(case_id)
        if not deleted:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Case with ID {case_id} not found",
            )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e),
        )


@router.get(
    "/search/query",
    response_model=CasesListResponseSchema,
    summary="Search cases",
    description="Search cases by title or description",
)
async def search_cases(
    q: str = Query(..., min_length=1, description="Search query"),
    limit: int = Query(100, ge=1, le=1000, description="Maximum results"),
):
    """
    Search cases by title or description.

    **Parameters:**
    - `q`: Search query (required)
    - `limit`: Maximum number of results (1-1000, default: 100)

    **Returns:**
    - List of matching cases

    **Raises:**
    - 400: Query parameter missing or invalid
    - 500: Database error
    """
    try:
        result = CaseService.search_cases(q, limit=limit)
        return CasesListResponseSchema(
            data=result["data"],
            count=result["count"],
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e),
        )