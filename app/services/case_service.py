"""
Case Service
Business logic for case operations
"""

from datetime import datetime
from typing import List, Optional

from app.config.database import get_db
from app.models.case import CaseModel
from app.schemas.case_schema import CaseCreateSchema, CaseUpdateSchema


class CaseService:
    """Service for case-related operations"""

    @staticmethod
    def create_case(case_data: CaseCreateSchema) -> dict:
        """
        Create a new case in the database

        Args:
            case_data: Case creation schema

        Returns:
            Created case data

        Raises:
            Exception: If database operation fails
        """
        try:
            db = get_db()

            case_dict = {
                "title": case_data.title,
                "description": case_data.description,
                "status": case_data.status or "open",
            }

            response = db.table("cases").insert(case_dict).execute()

            if response.data:
                return response.data[0]
            else:
                raise Exception("Failed to create case")

        except Exception as e:
            raise Exception(f"Error creating case: {str(e)}")

    @staticmethod
    def get_case(case_id: str) -> Optional[dict]:
        """
        Get a case by ID

        Args:
            case_id: Case ID (UUID)

        Returns:
            Case data or None if not found

        Raises:
            Exception: If database operation fails
        """
        try:
            db = get_db()
            response = db.table("cases").select("*").eq("id", case_id).execute()

            if response.data and len(response.data) > 0:
                return response.data[0]
            return None

        except Exception as e:
            raise Exception(f"Error fetching case: {str(e)}")

    @staticmethod
    def get_all_cases(limit: int = 100, offset: int = 0) -> dict:
        """
        Get all cases with pagination

        Args:
            limit: Maximum number of cases to return
            offset: Offset for pagination

        Returns:
            Dictionary with cases list and total count

        Raises:
            Exception: If database operation fails
        """
        try:
            db = get_db()

            # Get total count
            count_response = db.table("cases").select("id", count="exact").execute()
            total_count = len(count_response.data) if count_response.data else 0

            # Get paginated data
            response = (
                db.table("cases")
                .select("*")
                .order("created_at", desc=True)
                .range(offset, offset + limit - 1)
                .execute()
            )

            return {
                "data": response.data if response.data else [],
                "count": total_count,
            }

        except Exception as e:
            raise Exception(f"Error fetching cases: {str(e)}")

    @staticmethod
    def update_case(case_id: str, case_data: CaseUpdateSchema) -> Optional[dict]:
        """
        Update a case

        Args:
            case_id: Case ID (UUID)
            case_data: Case update schema

        Returns:
            Updated case data or None if not found

        Raises:
            Exception: If database operation fails
        """
        try:
            db = get_db()

            # Build update dictionary (only include provided fields)
            update_dict = case_data.model_dump(exclude_unset=True)

            if not update_dict:
                return CaseService.get_case(case_id)

            response = (
                db.table("cases")
                .update(update_dict)
                .eq("id", case_id)
                .execute()
            )

            if response.data and len(response.data) > 0:
                return response.data[0]
            return None

        except Exception as e:
            raise Exception(f"Error updating case: {str(e)}")

    @staticmethod
    def delete_case(case_id: str) -> bool:
        """
        Delete a case

        Args:
            case_id: Case ID (UUID)

        Returns:
            True if deleted, False if not found

        Raises:
            Exception: If database operation fails
        """
        try:
            db = get_db()
            response = db.table("cases").delete().eq("id", case_id).execute()

            return len(response.data) > 0 if response.data else False

        except Exception as e:
            raise Exception(f"Error deleting case: {str(e)}")

    @staticmethod
    def search_cases(query: str, limit: int = 100) -> dict:
        """
        Search cases by title or description

        Args:
            query: Search query
            limit: Maximum number of results

        Returns:
            Dictionary with matching cases and count

        Raises:
            Exception: If database operation fails
        """
        try:
            db = get_db()

            # Search in title and description
            response = (
                db.table("cases")
                .select("*")
                .or_(f"title.ilike.%{query}%,description.ilike.%{query}%")
                .limit(limit)
                .execute()
            )

            return {
                "data": response.data if response.data else [],
                "count": len(response.data) if response.data else 0,
            }

        except Exception as e:
            raise Exception(f"Error searching cases: {str(e)}")
