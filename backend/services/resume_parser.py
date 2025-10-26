"""Resume parsing service for extracting structured data from PDF and DOCX files."""

import re
from pathlib import Path
from typing import Dict, List, Any
from pypdf import PdfReader
import docx
import magic


def _extract_text_from_pdf(file_path: str) -> str:
    """
    Extract text from PDF file using pypdf.

    Args:
        file_path: Path to PDF file

    Returns:
        Extracted text content

    Raises:
        FileNotFoundError: If file doesn't exist
        PermissionError: If file cannot be accessed
        ValueError: If PDF is corrupted or invalid
    """
    try:
        text = ""
        with open(file_path, 'rb') as file:
            pdf_reader = PdfReader(file)
            for page in pdf_reader.pages:
                text += page.extract_text() + "\n"
        return text
    except FileNotFoundError:
        raise FileNotFoundError(f"PDF file not found: {file_path}")
    except PermissionError:
        raise PermissionError(f"Permission denied accessing PDF: {file_path}")
    except Exception as e:
        # Catch pypdf-specific errors and corrupted PDFs
        raise ValueError(f"Failed to parse PDF file: {str(e)}")


def _extract_text_from_docx(file_path: str) -> str:
    """
    Extract text from DOCX file using python-docx.

    Args:
        file_path: Path to DOCX file

    Returns:
        Extracted text content

    Raises:
        FileNotFoundError: If file doesn't exist
        PermissionError: If file cannot be accessed
        ValueError: If DOCX is corrupted or invalid
    """
    try:
        doc = docx.Document(file_path)
        text = ""

        # Extract text from paragraphs
        for paragraph in doc.paragraphs:
            text += paragraph.text + "\n"

        # Extract text from tables
        for table in doc.tables:
            for row in table.rows:
                for cell in row.cells:
                    text += cell.text + " "
            text += "\n"

        return text
    except FileNotFoundError:
        raise FileNotFoundError(f"DOCX file not found: {file_path}")
    except PermissionError:
        raise PermissionError(f"Permission denied accessing DOCX: {file_path}")
    except Exception as e:
        # Catch python-docx errors and corrupted DOCX files
        raise ValueError(f"Failed to parse DOCX file: {str(e)}")


def _parse_text_to_structure(text: str) -> Dict[str, Any]:
    """
    Parse extracted text into structured resume data using regex and heuristics.

    Args:
        text: Raw text extracted from resume

    Returns:
        Dictionary with structured resume fields
    """
    data = {
        "name": "",
        "email": "",
        "phone": "",
        "summary": "",
        "experience": [],
        "education": [],
        "skills": [],
        "projects": []
    }

    # Extract email using regex
    email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    email_match = re.search(email_pattern, text)
    if email_match:
        data["email"] = email_match.group()

    # Extract phone number using regex (supports various formats)
    phone_pattern = r'(\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}'
    phone_match = re.search(phone_pattern, text)
    if phone_match:
        data["phone"] = phone_match.group()

    # Extract name (heuristic: first non-empty line, typically at top of resume)
    lines = [line.strip() for line in text.split('\n') if line.strip()]
    if lines:
        # Name is usually the first line, exclude if it contains email or phone
        potential_name = lines[0]
        if '@' not in potential_name and not re.search(phone_pattern, potential_name):
            data["name"] = potential_name

    # Extract summary/objective (look for keywords)
    summary_keywords = ['summary', 'objective', 'profile', 'about']
    for i, line in enumerate(lines):
        if any(keyword in line.lower() for keyword in summary_keywords):
            # Capture next 3-5 lines as summary
            summary_lines = lines[i+1:min(i+6, len(lines))]
            data["summary"] = ' '.join(summary_lines)
            break

    # Extract experience (look for keywords and patterns)
    experience_keywords = ['experience', 'work history', 'employment']
    education_keywords = ['education', 'academic', 'degree']
    skills_keywords = ['skills', 'technical skills', 'competencies']
    projects_keywords = ['projects', 'portfolio']

    current_section = None
    section_content = []

    for line in lines:
        line_lower = line.lower()

        # Detect section headers
        if any(keyword in line_lower for keyword in experience_keywords):
            if current_section == 'experience' and section_content:
                data["experience"].append({"description": ' '.join(section_content)})
            current_section = 'experience'
            section_content = []
        elif any(keyword in line_lower for keyword in education_keywords):
            if current_section == 'education' and section_content:
                data["education"].append({"description": ' '.join(section_content)})
            current_section = 'education'
            section_content = []
        elif any(keyword in line_lower for keyword in skills_keywords):
            current_section = 'skills'
            section_content = []
        elif any(keyword in line_lower for keyword in projects_keywords):
            current_section = 'projects'
            section_content = []
        else:
            # Collect content for current section
            if current_section and line.strip():
                section_content.append(line)

    # Process remaining section content
    if current_section == 'experience' and section_content:
        data["experience"].append({"description": ' '.join(section_content)})
    elif current_section == 'education' and section_content:
        data["education"].append({"description": ' '.join(section_content)})
    elif current_section == 'skills' and section_content:
        # Split skills by common delimiters
        skills_text = ' '.join(section_content)
        data["skills"] = [s.strip() for s in re.split(r'[,;|•·]', skills_text) if s.strip()]
    elif current_section == 'projects' and section_content:
        data["projects"].append({"description": ' '.join(section_content)})

    return data


def _verify_file_magic_bytes(file_path: str, expected_type: str) -> bool:
    """
    Verify file contents match expected type by checking magic bytes.

    Args:
        file_path: Path to file
        expected_type: Expected file type ('pdf' or 'docx')

    Returns:
        True if magic bytes match expected type, False otherwise
    """
    try:
        with open(file_path, 'rb') as f:
            header = f.read(8)  # Read first 8 bytes

            if expected_type == 'pdf':
                # PDF files start with %PDF (hex: 25 50 44 46)
                return header.startswith(b'%PDF')
            elif expected_type == 'docx':
                # DOCX files are ZIP archives, start with PK (hex: 50 4B)
                # and contain specific OOXML structure
                if not header.startswith(b'PK\x03\x04'):
                    return False
                # Additional check: try to open as DOCX
                try:
                    import zipfile
                    with zipfile.ZipFile(file_path, 'r') as zip_file:
                        # DOCX must contain these files
                        required_files = ['[Content_Types].xml', 'word/document.xml']
                        return all(f in zip_file.namelist() for f in required_files)
                except (zipfile.BadZipFile, KeyError, EOFError):
                    return False
            return False
    except (FileNotFoundError, PermissionError, OSError):
        # File access issues - let calling function handle these
        return False
    except Exception:
        # Unexpected errors during validation
        return False


def _validate_file_type(file_path: str) -> tuple[bool, str]:
    """
    Validate file type using python-magic with magic bytes verification fallback.

    Args:
        file_path: Path to file

    Returns:
        Tuple of (is_valid, file_type) where file_type is 'pdf', 'docx', or 'unknown'
    """
    try:
        # Get file extension
        file_ext = Path(file_path).suffix.lower()

        # Try MIME type detection first
        mime = magic.Magic(mime=True)
        file_mime = mime.from_file(file_path)

        if file_mime == 'application/pdf':
            return True, 'pdf'
        elif file_mime == 'application/vnd.openxmlformats-officedocument.wordprocessingml.document':
            return True, 'docx'
        # Fallback to file extension with magic bytes verification
        elif file_mime == 'application/octet-stream':
            if file_ext == '.docx':
                # Verify DOCX magic bytes
                if _verify_file_magic_bytes(file_path, 'docx'):
                    return True, 'docx'
            elif file_ext == '.pdf':
                # Verify PDF magic bytes
                if _verify_file_magic_bytes(file_path, 'pdf'):
                    return True, 'pdf'
            return False, 'unknown'
        else:
            return False, 'unknown'
    except Exception:
        return False, 'unknown'


def parse_resume(file_path: str) -> Dict[str, Any]:
    """
    Parse a resume file and extract structured data.

    Args:
        file_path: Path to the resume file (PDF or DOCX)

    Returns:
        Dictionary containing parsed resume data with structure:
        {
            "success": bool,
            "name": str,
            "email": str,
            "phone": str,
            "summary": str,
            "experience": List[dict],
            "education": List[dict],
            "skills": List[str],
            "projects": List[dict],
            "error": str (only if success=False)
        }
    """
    try:
        # Validate file exists
        if not Path(file_path).exists():
            return {"success": False, "error": "File not found"}

        # Validate file type
        is_valid, file_type = _validate_file_type(file_path)
        if not is_valid:
            return {"success": False, "error": "Unsupported file format"}

        # Extract text based on file type
        if file_type == 'pdf':
            text = _extract_text_from_pdf(file_path)
        elif file_type == 'docx':
            text = _extract_text_from_docx(file_path)
        else:
            return {"success": False, "error": "Unsupported file format"}

        # Parse structured data from text
        parsed_data = _parse_text_to_structure(text)
        parsed_data["success"] = True

        return parsed_data

    except FileNotFoundError as e:
        return {"success": False, "error": f"File not found: {str(e)}"}
    except PermissionError as e:
        return {"success": False, "error": f"Permission denied: {str(e)}"}
    except ValueError as e:
        # Corrupted or invalid file errors from extraction functions
        return {"success": False, "error": f"Invalid file format: {str(e)}"}
    except UnicodeDecodeError as e:
        return {"success": False, "error": f"Encoding error - file may be corrupted: {str(e)}"}
    except MemoryError:
        return {"success": False, "error": "File too large to process"}
    except Exception as e:
        # Catch-all for unexpected errors with detailed message
        return {"success": False, "error": f"Unexpected error during parsing: {type(e).__name__}: {str(e)}"}
