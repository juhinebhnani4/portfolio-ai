"""
Manual test script for Interview Service question generation.

Run this script to test the interview service with different roles and industries.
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

from services.interview_service import get_interview_service  # noqa: E402


def test_question_generation(role: str, industry: str, num_questions: int = 7):
    """
    Test question generation for a specific role and industry.

    Args:
        role: Job role to test
        industry: Industry to test
        num_questions: Number of questions to generate

    Returns:
        True if test passes, False otherwise
    """
    print(f"\n{'=' * 80}")
    print(f"Testing: {role} in {industry}")
    print('=' * 80)

    # Generate questions
    print(f"\n⏳ Generating {num_questions} interview questions...")
    start_time = time.time()

    interview_service = get_interview_service()
    result = interview_service.generate_questions(role, industry, num_questions)

    end_time = time.time()
    elapsed = end_time - start_time

    print(f"⏱️  Response time: {elapsed:.2f} seconds")

    # Check success
    if not result.get("success"):
        print(f"❌ ERROR: Question generation failed: {result.get('error')}")
        return False

    # Validate questions
    questions = result.get("questions", [])

    if len(questions) < 5:
        print(f"❌ ERROR: Expected at least 5 questions, got {len(questions)}")
        return False

    print(f"✓ Generated {len(questions)} questions")

    # Validate question structure
    print("\n[Validating question structure...]")
    category_counts = {"behavioral": 0, "technical": 0, "situational": 0}
    required_fields = ['id', 'question', 'category']

    for i, q in enumerate(questions, 1):
        # Check required fields
        missing_fields = [field for field in required_fields if field not in q]
        if missing_fields:
            print(f"❌ ERROR: Question {i} missing fields: {missing_fields}")
            return False

        # Count categories
        category = q.get('category')
        if category in category_counts:
            category_counts[category] += 1

        # Validate question is non-empty
        if not q.get('question', '').strip():
            print(f"❌ ERROR: Question {i} has empty question text")
            return False

    print("✓ All questions have required fields (id, question, category)")

    # Display category distribution
    print("\n[Question Category Distribution:]")
    for category, count in category_counts.items():
        percentage = (count / len(questions)) * 100
        print(f"  {category.capitalize()}: {count} ({percentage:.0f}%)")

    # Check for mix of categories
    if all(count > 0 for count in category_counts.values()):
        print("✓ Questions include mix of all three categories")
    else:
        print("⚠️  WARNING: Not all question categories represented")

    # Display sample questions
    print("\n[Sample Questions:]")
    print("-" * 80)
    for i, q in enumerate(questions[:3], 1):
        print(f"\nQ{i} [{q['category'].upper()}]:")
        print(f"  {q['question']}")

    if len(questions) > 3:
        print(f"\n... and {len(questions) - 3} more questions")

    # Performance check
    print("\n[Performance Check:]")
    if elapsed <= 10:
        print(f"✓ Response time ({elapsed:.2f}s) is within 10 second requirement")
    else:
        print(f"⚠️  WARNING: Response time ({elapsed:.2f}s) exceeds 10 second target")

    return True


def run_all_tests():
    """Run all interview service tests."""
    print("=" * 80)
    print("INTERVIEW SERVICE MANUAL TEST")
    print("=" * 80)

    # Test scenarios matching Story 2.1 AC #7
    test_scenarios = [
        ("Software Engineer", "Tech", 7),
        ("Sales Representative", "SaaS", 7),
        ("Product Manager", "Fintech", 7),
    ]

    results = []

    for role, industry, num_questions in test_scenarios:
        success = test_question_generation(role, industry, num_questions)
        results.append((role, success))

        if not success:
            print(f"\n❌ Test failed for {role}")
        else:
            print(f"\n✓ Test passed for {role}")

    # Test edge cases
    print(f"\n{'=' * 80}")
    print("Testing Edge Cases")
    print('=' * 80)

    # Test with minimum questions
    print("\n[TEST: Minimum questions (5)]")
    interview_service = get_interview_service()
    result = interview_service.generate_questions("Data Analyst", "Healthcare", 5)
    if result.get("success") and len(result.get("questions", [])) >= 5:
        print("✓ Minimum question count works")
        results.append(("Minimum count", True))
    else:
        print("❌ Minimum question count failed")
        results.append(("Minimum count", False))

    # Test with maximum questions
    print("\n[TEST: Maximum questions (10)]")
    result = interview_service.generate_questions("Marketing Manager", "E-commerce", 10)
    if result.get("success") and len(result.get("questions", [])) >= 5:
        print("✓ Maximum question count works")
        results.append(("Maximum count", True))
    else:
        print("❌ Maximum question count failed")
        results.append(("Maximum count", False))

    # Test invalid inputs
    print("\n[TEST: Invalid inputs]")
    result = interview_service.generate_questions("", "", 7)
    if not result.get("success") and "error" in result:
        print("✓ Invalid input handled correctly")
        results.append(("Invalid input", True))
    else:
        print("❌ Invalid input not handled correctly")
        results.append(("Invalid input", False))

    # Summary
    print("\n" + "=" * 80)
    print("TEST SUMMARY")
    print("=" * 80)

    passed = sum(1 for _, success in results if success)
    total = len(results)

    print(f"\nTests Passed: {passed}/{total}")
    print("\nDetailed Results:")
    for role, success in results:
        status = "✓ PASS" if success else "❌ FAIL"
        print(f"  {status}: {role}")

    if passed == total:
        print("\n✓ ALL TESTS PASSED")
        return True
    else:
        print(f"\n❌ {total - passed} TEST(S) FAILED")
        return False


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
    success = run_all_tests()

    sys.exit(0 if success else 1)
