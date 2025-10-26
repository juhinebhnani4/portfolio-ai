"""
AI Service for Portfolio Generation using Claude AI.

This service transforms parsed resume data into structured portfolio content
using Anthropic's Claude AI with retry logic, caching, and error handling.
"""

import os
import json
import hashlib
from typing import Optional
from pathlib import Path
import anthropic

from .retry_utils import retry_with_exponential_backoff


# Portfolio generation prompt template
PORTFOLIO_GENERATION_PROMPT = """You are a professional portfolio writer helping job seekers create compelling portfolio websites.

Transform the following resume data into engaging portfolio content. Write in first person for the "about" section, and focus on achievements, impact, and quantifiable results.

Resume Data:
{resume_json}

Generate a JSON response with EXACTLY this structure:
{{
  "about": "A compelling 3-4 sentence professional bio in first person that highlights key strengths and career focus",
  "projects": [
    {{
      "title": "Project name from resume",
      "description": "2-3 sentence description emphasizing impact and results",
      "technologies": ["tech1", "tech2", "tech3"],
      "highlights": ["Specific achievement 1", "Specific achievement 2"]
    }}
  ],
  "skills": {{
    "technical": ["List of technical skills from resume"],
    "soft": ["Leadership", "Communication", "Problem-solving", etc.]
  }},
  "experience": [
    {{
      "title": "Job title from resume",
      "company": "Company name",
      "duration": "YYYY-YYYY or present",
      "achievements": ["Quantified achievement 1", "Quantified achievement 2", "Quantified achievement 3"]
    }}
  ],
  "contact": {{
    "email": "email from resume",
    "phone": "phone from resume (optional)",
    "linkedin": "linkedin URL if available",
    "github": "github URL if available"
  }}
}}

Rules:
- Extract ALL projects from the resume
- Convert experience descriptions into achievement-focused bullet points
- Infer soft skills from experience descriptions
- Use professional but engaging tone
- Quantify achievements whenever possible (percentages, numbers, scale)
- If information is missing, omit the field rather than inventing data
- Ensure valid JSON format in response
"""


class AIService:
    """Singleton service for Claude AI portfolio generation."""

    _instance: Optional['AIService'] = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self):
        """Initialize Anthropic client and cache directory."""
        if self._initialized:
            return

        # Load API key from environment
        api_key = os.getenv('CLAUDE_API_KEY')
        if not api_key:
            raise ValueError(
                "CLAUDE_API_KEY environment variable is required. "
                "Please set it in your .env file."
            )

        # Initialize Anthropic client
        self.client = anthropic.Anthropic(api_key=api_key)
        # Note: Using Haiku as API key doesn't have Sonnet access
        # For production, upgrade to claude-3-5-sonnet-20241022 when available
        self.model = "claude-3-haiku-20240307"  # Claude 3 Haiku
        self.max_tokens = 2048
        self.temperature = 0.7
        self.timeout = 30.0

        # Setup cache directory
        self.cache_dir = Path(__file__).parent.parent / '.cache'
        self.cache_dir.mkdir(exist_ok=True)

        self._initialized = True

    def _get_cache_key(self, resume_data: dict) -> str:
        """
        Generate cache key from resume data hash.

        Args:
            resume_data: Parsed resume dictionary

        Returns:
            MD5 hash string for cache filename
        """
        resume_json = json.dumps(resume_data, sort_keys=True)
        return hashlib.md5(resume_json.encode()).hexdigest()

    def _get_cached_response(self, cache_key: str) -> Optional[dict]:
        """
        Retrieve cached portfolio response if available.

        Args:
            cache_key: MD5 hash key for cached file

        Returns:
            Cached portfolio dict or None if not found
        """
        cache_file = self.cache_dir / f"{cache_key}.json"

        if cache_file.exists():
            try:
                with open(cache_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except (json.JSONDecodeError, IOError):
                # Invalid cache file, ignore and regenerate
                return None

        return None

    def _save_to_cache(self, cache_key: str, response_data: dict) -> None:
        """
        Save portfolio response to cache.

        Args:
            cache_key: MD5 hash key for cache filename
            response_data: Portfolio data to cache
        """
        cache_file = self.cache_dir / f"{cache_key}.json"

        try:
            with open(cache_file, 'w', encoding='utf-8') as f:
                json.dump(response_data, f, indent=2, ensure_ascii=False)
        except IOError as e:
            # Cache write failure is non-critical, log and continue
            print(f"Warning: Failed to write cache file: {e}")

    def _validate_portfolio_response(self, portfolio_data: dict) -> bool:
        """
        Validate that portfolio response contains all required sections.

        Args:
            portfolio_data: Generated portfolio dictionary

        Returns:
            True if all required sections present, False otherwise
        """
        required_sections = ['about', 'projects', 'skills', 'experience', 'contact']

        for section in required_sections:
            if section not in portfolio_data:
                return False

        # Validate nested structure
        if not isinstance(portfolio_data['projects'], list):
            return False
        if not isinstance(portfolio_data['skills'], dict):
            return False
        if not isinstance(portfolio_data['experience'], list):
            return False
        if not isinstance(portfolio_data['contact'], dict):
            return False

        return True

    def _call_claude_api(self, resume_data: dict) -> dict:
        """
        Call Claude API with retry logic and exponential backoff.

        Args:
            resume_data: Parsed resume dictionary

        Returns:
            Portfolio data dictionary

        Raises:
            Exception: If API call fails after all retries
        """
        resume_json = json.dumps(resume_data, indent=2)
        prompt = PORTFOLIO_GENERATION_PROMPT.format(resume_json=resume_json)

        def make_api_call():
            # Call Claude API
            message = self.client.messages.create(
                model=self.model,
                max_tokens=self.max_tokens,
                temperature=self.temperature,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

            # Extract text content from response
            response_text = message.content[0].text

            # Parse JSON response
            portfolio_data = json.loads(response_text)

            # Validate response structure
            if not self._validate_portfolio_response(portfolio_data):
                raise ValueError("Incomplete portfolio data from Claude API")

            return portfolio_data

        # Use shared retry utility
        return retry_with_exponential_backoff(make_api_call)

    def generate_portfolio_content(self, resume_data: dict) -> dict:
        """
        Generate portfolio content from parsed resume data using Claude AI.

        Args:
            resume_data: Parsed resume dictionary from resume_parser

        Returns:
            Dictionary with success status and portfolio data:
            {
                "success": true,
                "portfolio": {
                    "about": "...",
                    "projects": [...],
                    "skills": {...},
                    "experience": [...],
                    "contact": {...}
                }
            }

            Or error response:
            {
                "success": false,
                "error": "Error description"
            }
        """
        try:
            # Check cache first
            cache_key = self._get_cache_key(resume_data)
            cached_response = self._get_cached_response(cache_key)

            if cached_response:
                return {
                    "success": True,
                    "portfolio": cached_response,
                    "cached": True
                }

            # Call Claude API with retry logic
            portfolio_data = self._call_claude_api(resume_data)

            # Save to cache for future use
            self._save_to_cache(cache_key, portfolio_data)

            return {
                "success": True,
                "portfolio": portfolio_data,
                "cached": False
            }

        except anthropic.AuthenticationError:
            return {
                "success": False,
                "error": "Invalid Claude API key. Please check CLAUDE_API_KEY environment variable."
            }

        except Exception as e:
            error_message = str(e)

            # Return user-friendly error for API unavailability
            if "rate limit" in error_message.lower() or "timeout" in error_message.lower() or "connection" in error_message.lower():
                return {
                    "success": False,
                    "error": "Claude API unavailable"
                }

            return {
                "success": False,
                "error": error_message
            }


# Singleton instance getter
def get_ai_service() -> AIService:
    """Get the singleton AI service instance."""
    return AIService()
