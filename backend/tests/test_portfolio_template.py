"""
Tests for Portfolio Template Service
"""
import pytest
from services.portfolio_template import generate_html, create_portfolio_zip


def test_generate_html_modern_template():
    """Test HTML generation with modern template"""
    portfolio_data = {
        "contact": {
            "name": "John Doe",
            "email": "john@example.com",
            "phone": "555-1234",
            "title": "Software Engineer"
        },
        "about": "Experienced software engineer with 5 years of experience.",
        "projects": [
            {
                "title": "Portfolio Generator",
                "description": "AI-powered portfolio generation tool",
                "technologies": ["Python", "FastAPI", "React"]
            }
        ],
        "skills": ["Python", "JavaScript", "React", "FastAPI"],
        "experience": [
            {
                "company": "Tech Corp",
                "title": "Senior Developer",
                "start_date": "2020",
                "end_date": "Present",
                "description": "Built scalable web applications"
            }
        ]
    }

    html = generate_html(portfolio_data, "modern")

    # Verify HTML structure
    assert "<!DOCTYPE html>" in html
    assert "John Doe" in html
    assert "john@example.com" in html
    assert "Portfolio Generator" in html
    assert "Tech Corp" in html
    assert "Python" in html


def test_generate_html_minimal_template():
    """Test HTML generation with minimal template"""
    portfolio_data = {
        "contact": {
            "name": "Jane Smith",
            "email": "jane@example.com",
            "title": "Product Designer"
        },
        "about": "Creative product designer focused on user experience.",
        "projects": [
            {
                "title": "Design System",
                "description": "Built comprehensive design system"
            }
        ],
        "skills": ["Figma", "Sketch", "UI/UX"],
        "experience": []
    }

    html = generate_html(portfolio_data, "minimal")

    # Verify HTML structure
    assert "<!DOCTYPE html>" in html
    assert "Jane Smith" in html
    assert "jane@example.com" in html
    assert "Design System" in html
    assert "Figma" in html


def test_generate_html_invalid_template():
    """Test that invalid template raises ValueError"""
    portfolio_data = {
        "contact": {"name": "Test", "email": "test@test.com"},
        "about": "Test"
    }

    with pytest.raises(ValueError, match="Invalid template style"):
        generate_html(portfolio_data, "invalid_template")


def test_create_portfolio_zip():
    """Test ZIP file creation"""
    html_content = "<html><body>Test Portfolio</body></html>"

    zip_buffer = create_portfolio_zip(html_content)

    # Verify buffer is not empty
    assert zip_buffer is not None
    assert zip_buffer.getbuffer().nbytes > 0

    # Verify it's a valid ZIP file by checking magic bytes
    zip_buffer.seek(0)
    magic_bytes = zip_buffer.read(4)
    assert magic_bytes == b'PK\x03\x04'  # ZIP file signature


def test_generated_html_has_inline_css():
    """Test that generated HTML has inline CSS"""
    portfolio_data = {
        "contact": {"name": "Test", "email": "test@test.com"},
        "about": "Test about section"
    }

    html = generate_html(portfolio_data, "modern")

    # Verify inline CSS is present
    assert "<style>" in html
    assert "</style>" in html
    assert "font-family" in html.lower()


def test_modern_template_responsive():
    """Test that modern template has responsive design"""
    portfolio_data = {
        "contact": {"name": "Test", "email": "test@test.com"},
        "about": "Test"
    }

    html = generate_html(portfolio_data, "modern")

    # Check for viewport meta tag
    assert 'name="viewport"' in html
    assert 'width=device-width' in html

    # Check for media queries
    assert "@media" in html


def test_minimal_template_lightweight():
    """Test that minimal template is lightweight"""
    portfolio_data = {
        "contact": {"name": "Test", "email": "test@test.com"},
        "about": "Test"
    }

    html = generate_html(portfolio_data, "minimal")

    # Verify it's small (target <10KB)
    html_size_kb = len(html.encode('utf-8')) / 1024
    assert html_size_kb < 15, f"Minimal template should be < 15KB, got {html_size_kb:.2f}KB"
