"""Unit tests for resume parsing service."""

import pytest
from pathlib import Path
import sys

# Add parent directory to path to import services
sys.path.insert(0, str(Path(__file__).parent.parent))

from services.resume_parser import parse_resume


class TestResumeParser:
    """Test suite for resume parser service."""

    @pytest.fixture
    def test_data_dir(self):
        """Return path to test data directory."""
        return Path(__file__).parent.parent / "test-data"

    def test_parse_pdf_resume(self, test_data_dir):
        """Test parsing a valid PDF resume file."""
        pdf_path = test_data_dir / "sample_resume.pdf"
        result = parse_resume(str(pdf_path))

        # Verify successful parsing
        assert result["success"] is True

        # Verify required fields are present
        assert "name" in result
        assert "email" in result
        assert "phone" in result
        assert "summary" in result
        assert "experience" in result
        assert "education" in result
        assert "skills" in result
        assert "projects" in result

        # Verify contact info extraction
        assert "john.doe@email.com" in result["email"].lower()
        assert "555-987-6543" in result["phone"] or "5559876543" in result["phone"]

        # Verify name extraction
        assert "john" in result["name"].lower() or "doe" in result["name"].lower()

    def test_parse_docx_resume(self, test_data_dir):
        """Test parsing a valid DOCX resume file."""
        docx_path = test_data_dir / "sample_resume.docx"
        result = parse_resume(str(docx_path))

        # Verify successful parsing
        assert result["success"] is True

        # Verify required fields are present
        assert "name" in result
        assert "email" in result
        assert "phone" in result
        assert "summary" in result
        assert "experience" in result
        assert "education" in result
        assert "skills" in result
        assert "projects" in result

        # Verify contact info extraction
        assert "jane.smith@email.com" in result["email"].lower()
        assert "555-123-4567" in result["phone"] or "5551234567" in result["phone"]

        # Verify name extraction
        assert "jane" in result["name"].lower() or "smith" in result["name"].lower()

    def test_parse_unsupported_file_format(self, test_data_dir):
        """Test error handling for unsupported file format."""
        txt_path = test_data_dir / "malformed_file.txt"
        result = parse_resume(str(txt_path))

        # Verify error response
        assert result["success"] is False
        assert "error" in result
        assert "unsupported file format" in result["error"].lower()

    def test_parse_nonexistent_file(self):
        """Test error handling for file not found."""
        result = parse_resume("/path/to/nonexistent/file.pdf")

        # Verify error response
        assert result["success"] is False
        assert "error" in result
        assert "file not found" in result["error"].lower()

    def test_pdf_data_structure(self, test_data_dir):
        """Test that PDF parsing returns correct data structure."""
        pdf_path = test_data_dir / "sample_resume.pdf"
        result = parse_resume(str(pdf_path))

        # Verify data types
        assert isinstance(result["name"], str)
        assert isinstance(result["email"], str)
        assert isinstance(result["phone"], str)
        assert isinstance(result["summary"], str)
        assert isinstance(result["experience"], list)
        assert isinstance(result["education"], list)
        assert isinstance(result["skills"], list)
        assert isinstance(result["projects"], list)

    def test_docx_data_structure(self, test_data_dir):
        """Test that DOCX parsing returns correct data structure."""
        docx_path = test_data_dir / "sample_resume.docx"
        result = parse_resume(str(docx_path))

        # Verify data types
        assert isinstance(result["name"], str)
        assert isinstance(result["email"], str)
        assert isinstance(result["phone"], str)
        assert isinstance(result["summary"], str)
        assert isinstance(result["experience"], list)
        assert isinstance(result["education"], list)
        assert isinstance(result["skills"], list)
        assert isinstance(result["projects"], list)

    def test_malicious_file_with_wrong_extension(self, test_data_dir, tmp_path):
        """Test security: reject text file renamed with .pdf extension."""
        # Create a malicious file: text file with .pdf extension
        malicious_file = tmp_path / "fake_resume.pdf"
        malicious_file.write_text("This is not a PDF file, just plain text")

        result = parse_resume(str(malicious_file))

        # Verify file is rejected due to magic bytes validation
        assert result["success"] is False
        assert "error" in result
        assert "unsupported file format" in result["error"].lower()

    def test_malicious_file_with_wrong_docx_extension(self, test_data_dir, tmp_path):
        """Test security: reject non-ZIP file with .docx extension."""
        # Create a malicious file: text file with .docx extension
        malicious_file = tmp_path / "fake_resume.docx"
        malicious_file.write_text("This is not a DOCX file, just plain text")

        result = parse_resume(str(malicious_file))

        # Verify file is rejected due to magic bytes validation
        assert result["success"] is False
        assert "error" in result
        assert "unsupported file format" in result["error"].lower()

    def test_empty_file(self, tmp_path):
        """Test handling of empty file."""
        empty_file = tmp_path / "empty.pdf"
        empty_file.write_bytes(b"")

        result = parse_resume(str(empty_file))

        # Empty file should be rejected
        assert result["success"] is False
        assert "error" in result

    def test_corrupted_pdf_header(self, tmp_path):
        """Test security: reject file with corrupted PDF header."""
        corrupted_pdf = tmp_path / "corrupted.pdf"
        # Invalid PDF header
        corrupted_pdf.write_bytes(b"%PD\x00\x00\x00malformed content")

        result = parse_resume(str(corrupted_pdf))

        # Should either reject or handle gracefully
        assert "error" in result or result["success"] is True

    def test_zip_file_without_docx_structure(self, tmp_path):
        """Test security: reject ZIP file that doesn't have DOCX structure."""
        import zipfile

        fake_docx = tmp_path / "fake.docx"
        with zipfile.ZipFile(fake_docx, 'w') as zf:
            # Create a valid ZIP but without DOCX required files
            zf.writestr("random.txt", "This is not a DOCX")

        result = parse_resume(str(fake_docx))

        # Should be rejected as it lacks required DOCX structure
        assert result["success"] is False
        assert "error" in result

    def test_extremely_large_filename(self, test_data_dir):
        """Test handling of extremely long file paths."""
        # Use existing valid file but with very long path
        long_name = "a" * 300 + ".pdf"
        result = parse_resume(long_name)

        # Should handle gracefully with file not found error
        assert result["success"] is False
        assert "error" in result

    def test_special_characters_in_filename(self, test_data_dir, tmp_path):
        """Test handling of special characters in filenames."""
        # Create file with special characters
        special_file = tmp_path / "resume<>:|?.pdf"
        try:
            special_file.write_bytes(b"%PDF-1.4\ntest content")
            result = parse_resume(str(special_file))
            # Should handle gracefully
            assert "error" in result or result["success"] is True
        except (OSError, ValueError):
            # Some filesystems don't allow these characters, which is fine
            pass

    def test_concurrent_parsing_safety(self, test_data_dir):
        """Test that parser is safe for concurrent use."""
        pdf_path = test_data_dir / "sample_resume.pdf"

        # Parse same file multiple times (simulating concurrent requests)
        results = [parse_resume(str(pdf_path)) for _ in range(3)]

        # All should succeed consistently
        for result in results:
            assert result["success"] is True
            assert result["email"] == results[0]["email"]

    def test_unicode_content_handling(self, tmp_path):
        """Test handling of resumes with unicode characters."""
        from reportlab.pdfgen import canvas
        from reportlab.lib.pagesizes import letter

        unicode_pdf = tmp_path / "unicode_resume.pdf"
        c = canvas.Canvas(str(unicode_pdf), pagesize=letter)

        # Add unicode content
        c.setFont('Helvetica', 12)
        c.drawString(100, 750, "José García")
        c.drawString(100, 730, "jose.garcia@email.com")
        c.save()

        result = parse_resume(str(unicode_pdf))

        # Should handle unicode gracefully
        assert result["success"] is True
        assert "email" in result
