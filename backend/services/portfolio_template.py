"""
Portfolio Template Service

Generates HTML portfolios from structured data using Jinja2 templates.
Supports multiple template styles: 'modern' and 'minimal'.
"""

from jinja2 import Environment, FileSystemLoader, select_autoescape
from pathlib import Path
from typing import Dict, Optional
from io import BytesIO
import zipfile


class PortfolioTemplateService:
    """Service for generating HTML portfolio templates"""

    def __init__(self):
        """Initialize Jinja2 environment with template directory"""
        template_dir = Path(__file__).parent.parent / "templates"
        self.env = Environment(
            loader=FileSystemLoader(str(template_dir)),
            autoescape=select_autoescape(['html', 'xml'])
        )

    def generate_html(self, portfolio_data: dict, template_style: str) -> str:
        """
        Generate HTML from portfolio data using specified template.

        Args:
            portfolio_data: Dictionary containing portfolio sections
                Expected structure:
                {
                    "contact": {"name": str, "email": str, "phone": str, ...},
                    "about": str,
                    "projects": [{"title": str, "description": str, ...}],
                    "skills": [str, ...],
                    "experience": [{"company": str, "title": str, ...}],
                    "education": [{"institution": str, "degree": str, ...}]
                }
            template_style: Template name ('modern' or 'minimal')

        Returns:
            str: Rendered HTML content

        Raises:
            ValueError: If template_style is not supported
        """
        # Validate template style
        valid_templates = ['modern', 'minimal']
        if template_style not in valid_templates:
            raise ValueError(
                f"Invalid template style '{template_style}'. "
                f"Must be one of: {', '.join(valid_templates)}"
            )

        # Load template
        template_filename = f"{template_style}.html"
        try:
            template = self.env.get_template(template_filename)
        except Exception as e:
            raise ValueError(f"Failed to load template '{template_filename}': {str(e)}")

        # Render template with portfolio data
        html_content = template.render(portfolio=portfolio_data)

        return html_content

    def create_portfolio_zip(self, html_content: str, filename: str = "portfolio") -> BytesIO:
        """
        Create a ZIP file containing the portfolio HTML.

        Args:
            html_content: Rendered HTML content
            filename: Base filename for the portfolio (default: "portfolio")

        Returns:
            BytesIO: In-memory ZIP file buffer

        Note:
            CSS is inline in the HTML, so only index.html is included in the ZIP.
        """
        zip_buffer = BytesIO()

        with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as zip_file:
            # Add the HTML file as index.html
            zip_file.writestr('index.html', html_content)

        # Reset buffer position to beginning for reading
        zip_buffer.seek(0)

        return zip_buffer


# Module-level functions for convenient usage
def generate_html(portfolio_data: dict, template_style: str) -> str:
    """
    Convenience function to generate HTML without instantiating service.

    Args:
        portfolio_data: Dictionary containing portfolio sections
        template_style: Template name ('modern' or 'minimal')

    Returns:
        str: Rendered HTML content
    """
    service = PortfolioTemplateService()
    return service.generate_html(portfolio_data, template_style)


def create_portfolio_zip(html_content: str, filename: str = "portfolio") -> BytesIO:
    """
    Convenience function to create portfolio ZIP without instantiating service.

    Args:
        html_content: Rendered HTML content
        filename: Base filename for the portfolio (default: "portfolio")

    Returns:
        BytesIO: In-memory ZIP file buffer
    """
    service = PortfolioTemplateService()
    return service.create_portfolio_zip(html_content, filename)
