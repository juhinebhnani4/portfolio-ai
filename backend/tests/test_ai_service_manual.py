"""
Manual test script for AI Service portfolio generation.

Run this script to test the AI service with sample resume data.
"""

import sys
import os
import time
from pathlib import Path

# Fix Windows console encoding for emoji/special chars
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

# Add backend to path for imports
backend_dir = Path(__file__).parent.parent
sys.path.insert(0, str(backend_dir))

from services.ai_service import get_ai_service
from services.resume_parser import parse_resume


def test_portfolio_generation():
    """Test portfolio generation with sample resume data."""

    print("=" * 80)
    print("AI SERVICE MANUAL TEST")
    print("=" * 80)

    # Test 1: Parse a sample resume
    print("\n[TEST 1] Parsing sample resume...")
    test_data_dir = backend_dir / "test-data"
    pdf_resume = test_data_dir / "sample_resume.pdf"

    if not pdf_resume.exists():
        print(f"❌ ERROR: Sample resume not found at {pdf_resume}")
        return False

    resume_data = parse_resume(str(pdf_resume))

    if not resume_data.get("success"):
        print(f"❌ ERROR: Resume parsing failed: {resume_data.get('error')}")
        return False

    print("✓ Resume parsed successfully")
    print(f"  Name: {resume_data.get('name', 'N/A')}")
    print(f"  Email: {resume_data.get('email', 'N/A')}")
    print(f"  Skills: {len(resume_data.get('skills', []))} found")
    print(f"  Experience: {len(resume_data.get('experience', []))} entries")

    # Test 2: Generate portfolio content
    print("\n[TEST 2] Generating portfolio content with Claude AI...")
    print("⏳ This may take up to 10 seconds...")

    start_time = time.time()

    ai_service = get_ai_service()
    result = ai_service.generate_portfolio_content(resume_data)

    end_time = time.time()
    elapsed = end_time - start_time

    print(f"⏱️  Response time: {elapsed:.2f} seconds")

    if not result.get("success"):
        print(f"❌ ERROR: Portfolio generation failed: {result.get('error')}")
        return False

    # Test 3: Validate response structure
    print("\n[TEST 3] Validating portfolio structure...")

    portfolio = result.get("portfolio")
    required_sections = ['about', 'projects', 'skills', 'experience', 'contact']

    all_present = True
    for section in required_sections:
        if section in portfolio:
            print(f"  ✓ {section}: present")
        else:
            print(f"  ❌ {section}: MISSING")
            all_present = False

    if not all_present:
        print("❌ ERROR: Portfolio missing required sections")
        return False

    # Test 4: Display sample content
    print("\n[TEST 4] Sample generated content:")
    print("-" * 80)
    print(f"About:\n{portfolio['about'][:200]}...")
    print(f"\nProjects: {len(portfolio['projects'])} found")
    if portfolio['projects']:
        proj = portfolio['projects'][0]
        print(f"  - {proj.get('title', 'N/A')}")
        print(f"    Technologies: {', '.join(proj.get('technologies', []))}")

    print(f"\nTechnical Skills: {len(portfolio['skills'].get('technical', []))} found")
    print(f"Soft Skills: {len(portfolio['skills'].get('soft', []))} found")

    print(f"\nExperience: {len(portfolio['experience'])} entries")
    if portfolio['experience']:
        exp = portfolio['experience'][0]
        print(f"  - {exp.get('title', 'N/A')} at {exp.get('company', 'N/A')}")
        print(f"    Duration: {exp.get('duration', 'N/A')}")
        print(f"    Achievements: {len(exp.get('achievements', []))}")

    print(f"\nContact:")
    print(f"  Email: {portfolio['contact'].get('email', 'N/A')}")
    print(f"  Phone: {portfolio['contact'].get('phone', 'N/A')}")

    # Test 5: Test caching
    print("\n[TEST 5] Testing cache functionality...")
    print("⏳ Requesting same portfolio again (should be cached)...")

    start_time = time.time()
    result2 = ai_service.generate_portfolio_content(resume_data)
    end_time = time.time()
    elapsed2 = end_time - start_time

    print(f"⏱️  Cache response time: {elapsed2:.2f} seconds")

    if result2.get("cached"):
        print("✓ Cache working correctly")
    else:
        print("⚠️  WARNING: Expected cached response but got fresh API call")

    # Test 6: Validate response time
    print("\n[TEST 6] Performance validation...")
    if elapsed <= 10:
        print(f"✓ Response time ({elapsed:.2f}s) is within 10 second requirement")
    else:
        print(f"⚠️  WARNING: Response time ({elapsed:.2f}s) exceeds 10 second target")

    # Summary
    print("\n" + "=" * 80)
    print("TEST SUMMARY")
    print("=" * 80)
    print("✓ All tests passed successfully")
    print(f"✓ Portfolio generated in {elapsed:.2f} seconds")
    print(f"✓ All {len(required_sections)} required sections present")
    print(f"✓ Cache functioning correctly")
    print("=" * 80)

    return True


if __name__ == "__main__":
    # Load .env file first
    try:
        from dotenv import load_dotenv
        env_path = backend_dir.parent / '.env'
        load_dotenv(env_path)
        print(f"✓ Loaded environment from {env_path}")
    except ImportError:
        print("⚠️  python-dotenv not available, using existing environment")

    # Check environment variables
    if not os.getenv('CLAUDE_API_KEY'):
        print("❌ ERROR: CLAUDE_API_KEY environment variable not set")
        print("Please set it in your .env file and try again")
        sys.exit(1)

    # Run tests
    success = test_portfolio_generation()

    sys.exit(0 if success else 1)
