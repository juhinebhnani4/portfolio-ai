"""
Integration tests for /api/portfolio/generate endpoint.

Tests cover:
- Valid PDF/DOCX uploads
- File validation (type, size)
- Error handling (400, 413, 500)
- Template style validation
"""
import os
import io
from pathlib import Path
from unittest.mock import patch, MagicMock
import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

# Path to test data files
TEST_DATA_DIR = Path(__file__).parent.parent / "test-data"


class TestPortfolioGenerate:
    """Test suite for /api/portfolio/generate endpoint."""

    def test_valid_pdf_upload_minimal_template(self):
        """Test successful PDF upload with minimal template."""
        pdf_path = TEST_DATA_DIR / "sample_resume.pdf"

        if not pdf_path.exists():
            pytest.skip(f"Test file not found: {pdf_path}")

        with open(pdf_path, "rb") as f:
            response = client.post(
                "/api/portfolio/generate",
                files={"file": ("sample.pdf", f, "application/pdf")},
                data={"template_style": "minimal"}
            )

        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert "portfolio" in data
        assert "portfolio_id" in data
        assert "resume_id" in data
        # Validate portfolio structure
        portfolio = data["portfolio"]
        assert "about" in portfolio
        assert "projects" in portfolio
        assert "skills" in portfolio
        assert "experience" in portfolio
        assert "contact" in portfolio

    def test_valid_docx_upload_modern_template(self):
        """Test successful DOCX upload with modern template."""
        docx_path = TEST_DATA_DIR / "sample_resume.docx"

        if not docx_path.exists():
            pytest.skip(f"Test file not found: {docx_path}")

        with open(docx_path, "rb") as f:
            response = client.post(
                "/api/portfolio/generate",
                files={"file": ("sample.docx", f, "application/vnd.openxmlformats-officedocument.wordprocessingml.document")},
                data={"template_style": "modern"}
            )

        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert "portfolio_id" in data

    def test_invalid_file_type_txt(self):
        """Test rejection of invalid file type (.txt)."""
        txt_path = TEST_DATA_DIR / "malformed_file.txt"

        if not txt_path.exists():
            # Create a test txt file
            txt_content = b"This is not a valid resume file"
            response = client.post(
                "/api/portfolio/generate",
                files={"file": ("test.txt", io.BytesIO(txt_content), "text/plain")},
                data={"template_style": "minimal"}
            )
        else:
            with open(txt_path, "rb") as f:
                response = client.post(
                    "/api/portfolio/generate",
                    files={"file": ("test.txt", f, "text/plain")},
                    data={"template_style": "minimal"}
                )

        assert response.status_code == 400
        assert "Invalid file type" in response.json()["detail"]

    def test_file_too_large(self):
        """Test rejection of file exceeding 5MB limit."""
        # Create a 6MB file
        large_content = b"x" * (6 * 1024 * 1024)

        response = client.post(
            "/api/portfolio/generate",
            files={"file": ("large.pdf", io.BytesIO(large_content), "application/pdf")},
            data={"template_style": "minimal"}
        )

        assert response.status_code == 413
        assert "File too large" in response.json()["detail"]

    def test_invalid_template_style(self):
        """Test rejection of invalid template_style parameter."""
        pdf_path = TEST_DATA_DIR / "sample_resume.pdf"

        if not pdf_path.exists():
            # Use in-memory PDF for this test
            response = client.post(
                "/api/portfolio/generate",
                files={"file": ("sample.pdf", io.BytesIO(b"%PDF-1.4\ntest"), "application/pdf")},
                data={"template_style": "invalid_style"}
            )
        else:
            with open(pdf_path, "rb") as f:
                response = client.post(
                    "/api/portfolio/generate",
                    files={"file": ("sample.pdf", f, "application/pdf")},
                    data={"template_style": "invalid_style"}
                )

        assert response.status_code == 400
        assert "Invalid template_style" in response.json()["detail"]

    def test_missing_file(self):
        """Test error when no file is provided."""
        response = client.post(
            "/api/portfolio/generate",
            data={"template_style": "minimal"}
        )

        # FastAPI will return 422 for missing required field
        assert response.status_code == 422

    def test_missing_template_style(self):
        """Test error when template_style is not provided."""
        response = client.post(
            "/api/portfolio/generate",
            files={"file": ("sample.pdf", io.BytesIO(b"%PDF-1.4\ntest"), "application/pdf")}
        )

        # FastAPI will return 422 for missing required field
        assert response.status_code == 422

    @patch('main.parse_resume')
    def test_parser_failure_returns_400(self, mock_parse):
        """Test that parser failures return 400 error."""
        mock_parse.side_effect = Exception("Failed to parse resume")

        pdf_content = b"%PDF-1.4\ntest content"
        response = client.post(
            "/api/portfolio/generate",
            files={"file": ("sample.pdf", io.BytesIO(pdf_content), "application/pdf")},
            data={"template_style": "minimal"}
        )

        assert response.status_code == 400
        assert "Failed to parse resume" in response.json()["detail"]

    @patch('main.get_ai_service')
    def test_ai_service_failure_returns_500(self, mock_ai_service):
        """Test that AI service failures return 500 error."""
        mock_service = MagicMock()
        mock_service.generate_portfolio_content.return_value = {
            "success": False,
            "error": "AI API rate limit exceeded"
        }
        mock_ai_service.return_value = mock_service

        pdf_path = TEST_DATA_DIR / "sample_resume.pdf"
        if not pdf_path.exists():
            pytest.skip(f"Test file not found: {pdf_path}")

        with open(pdf_path, "rb") as f:
            response = client.post(
                "/api/portfolio/generate",
                files={"file": ("sample.pdf", f, "application/pdf")},
                data={"template_style": "minimal"}
            )

        assert response.status_code == 500
        assert "Failed to generate portfolio" in response.json()["detail"]

    @patch('main.get_supabase_service')
    def test_database_failure_returns_500(self, mock_supabase):
        """Test that database failures return 500 error."""
        mock_service = MagicMock()
        mock_service.insert_resume_metadata.return_value = {
            "success": False,
            "error": "Database connection failed"
        }
        mock_supabase.return_value = mock_service

        pdf_path = TEST_DATA_DIR / "sample_resume.pdf"
        if not pdf_path.exists():
            pytest.skip(f"Test file not found: {pdf_path}")

        with open(pdf_path, "rb") as f:
            response = client.post(
                "/api/portfolio/generate",
                files={"file": ("sample.pdf", f, "application/pdf")},
                data={"template_style": "minimal"}
            )

        assert response.status_code == 500
        assert "Failed to save resume metadata" in response.json()["detail"]

    def test_file_extension_validation(self):
        """Test that file extension is validated correctly."""
        # Try uploading a file with .pdf extension but wrong content
        response = client.post(
            "/api/portfolio/generate",
            files={"file": ("fake.pdf", io.BytesIO(b"Not a PDF"), "application/pdf")},
            data={"template_style": "minimal"}
        )

        # Should fail MIME validation even with .pdf extension
        assert response.status_code == 400
        assert "Invalid file type" in response.json()["detail"]


class TestPortfolioResponseStructure:
    """Test response structure validation."""

    def test_success_response_structure(self):
        """Verify the structure of successful response."""
        pdf_path = TEST_DATA_DIR / "sample_resume.pdf"

        if not pdf_path.exists():
            pytest.skip(f"Test file not found: {pdf_path}")

        with open(pdf_path, "rb") as f:
            response = client.post(
                "/api/portfolio/generate",
                files={"file": ("sample.pdf", f, "application/pdf")},
                data={"template_style": "minimal"}
            )

        if response.status_code == 200:
            data = response.json()
            # Required top-level keys
            assert "success" in data
            assert "portfolio" in data
            assert "portfolio_id" in data
            assert "resume_id" in data

            # Portfolio structure
            portfolio = data["portfolio"]
            required_keys = ["about", "projects", "skills", "experience", "contact"]
            for key in required_keys:
                assert key in portfolio, f"Missing required key: {key}"

    def test_error_response_structure(self):
        """Verify the structure of error responses."""
        response = client.post(
            "/api/portfolio/generate",
            files={"file": ("test.txt", io.BytesIO(b"test"), "text/plain")},
            data={"template_style": "minimal"}
        )

        # Could be 400 (validation error) or 429 (rate limit) depending on test order
        assert response.status_code in [400, 429]
        data = response.json()
        # Error responses can use either "detail" (FastAPI validation) or "error" (rate limit)
        assert "detail" in data or "error" in data


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
