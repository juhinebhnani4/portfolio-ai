"""
Supabase service for backend operations.
Uses service role key for admin-level access to storage and database.
"""
import os
from supabase import create_client, Client
from typing import Optional


class SupabaseService:
    """Service class for Supabase operations with service role privileges."""

    def __init__(self):
        """Initialize Supabase client with service role key."""
        self.url = os.getenv("SUPABASE_URL")
        self.service_key = os.getenv("SUPABASE_SERVICE_KEY")

        if not self.url or not self.service_key:
            raise ValueError(
                "Missing Supabase credentials. Please set SUPABASE_URL and SUPABASE_SERVICE_KEY in .env"
            )

        self.client: Client = create_client(self.url, self.service_key)

    def upload_file(
        self,
        bucket_name: str,
        file_path: str,
        file_data: bytes,
        content_type: Optional[str] = None
    ) -> dict:
        """
        Upload a file to Supabase Storage.

        Args:
            bucket_name: Name of the storage bucket
            file_path: Path within the bucket (e.g., 'resumes/file.pdf')
            file_data: Binary file data
            content_type: MIME type of the file

        Returns:
            dict with 'path' and 'url' keys
        """
        try:
            # Upload file to storage
            response = self.client.storage.from_(bucket_name).upload(
                path=file_path,
                file=file_data,
                file_options={"content-type": content_type} if content_type else {}
            )

            # Get public URL (or signed URL for private buckets)
            public_url = self.client.storage.from_(bucket_name).get_public_url(file_path)

            return {
                "success": True,
                "path": file_path,
                "url": public_url
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }

    def get_signed_url(self, bucket_name: str, file_path: str, expires_in: int = 3600) -> str:
        """
        Generate a signed URL for private file access.

        Args:
            bucket_name: Name of the storage bucket
            file_path: Path to the file in the bucket
            expires_in: URL expiration time in seconds (default: 1 hour)

        Returns:
            Signed URL string
        """
        response = self.client.storage.from_(bucket_name).create_signed_url(
            file_path,
            expires_in
        )
        return response.get("signedURL", "")

    def delete_file(self, bucket_name: str, file_path: str) -> dict:
        """
        Delete a file from Supabase Storage.

        Args:
            bucket_name: Name of the storage bucket
            file_path: Path to the file to delete

        Returns:
            dict with success status
        """
        try:
            self.client.storage.from_(bucket_name).remove([file_path])
            return {"success": True}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def insert_resume_metadata(self, filename: str, file_size: int, user_id: Optional[str] = None) -> dict:
        """
        Insert resume metadata into database.

        Args:
            filename: Original filename
            file_size: File size in bytes
            user_id: Optional user ID

        Returns:
            dict with resume_id
        """
        try:
            data = {
                "filename": filename,
                "file_size": file_size,
                "parsing_status": "pending"
            }
            if user_id:
                data["user_id"] = user_id

            response = self.client.table("resume_metadata").insert(data).execute()
            return {
                "success": True,
                "resume_id": response.data[0]["id"]
            }
        except Exception as e:
            return {"success": False, "error": str(e)}

    def insert_portfolio(self, resume_id: str, template_style: str, portfolio_data: dict) -> dict:
        """
        Insert portfolio data into database.

        Args:
            resume_id: UUID of the resume
            template_style: Template style ('minimal' or 'modern')
            portfolio_data: Portfolio content as dict

        Returns:
            dict with portfolio_id
        """
        try:
            data = {
                "resume_id": resume_id,
                "template_style": template_style,
                "portfolio_data": portfolio_data
            }
            response = self.client.table("portfolios").insert(data).execute()
            return {
                "success": True,
                "portfolio_id": response.data[0]["id"]
            }
        except Exception as e:
            return {"success": False, "error": str(e)}

    def get_portfolio(self, portfolio_id: str) -> dict:
        """
        Retrieve portfolio by ID.

        Args:
            portfolio_id: UUID of the portfolio

        Returns:
            dict with portfolio data or error
        """
        try:
            response = self.client.table("portfolios").select("*").eq("id", portfolio_id).execute()

            if not response.data or len(response.data) == 0:
                return {"success": False, "error": "Portfolio not found"}

            return {
                "success": True,
                "portfolio": response.data[0]
            }
        except Exception as e:
            return {"success": False, "error": str(e)}

    def increment_download_count(self, portfolio_id: str) -> dict:
        """
        Increment the download_count for a portfolio.

        Args:
            portfolio_id: UUID of the portfolio

        Returns:
            dict with success status
        """
        try:
            # Get current count
            response = self.client.table("portfolios").select("download_count").eq("id", portfolio_id).execute()

            if not response.data or len(response.data) == 0:
                return {"success": False, "error": "Portfolio not found"}

            current_count = response.data[0].get("download_count", 0) or 0

            # Update count
            self.client.table("portfolios").update({
                "download_count": current_count + 1
            }).eq("id", portfolio_id).execute()

            return {"success": True}
        except Exception as e:
            return {"success": False, "error": str(e)}


# Singleton instance
_supabase_service: Optional[SupabaseService] = None


def get_supabase_service() -> SupabaseService:
    """Get or create the Supabase service singleton instance."""
    global _supabase_service
    if _supabase_service is None:
        _supabase_service = SupabaseService()
    return _supabase_service
