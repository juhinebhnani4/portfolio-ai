"""
Manual test script for interview answer evaluation service.

Tests 5 sample question/answer pairs with varying quality levels:
1. Excellent STAR answer
2. Good answer with room for improvement
3. Average vague answer
4. Poor very short answer
5. Off-topic answer

Run with: python backend/tests/test_interview_evaluation.py
"""

import sys
import os
import time
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from project root
project_root = Path(__file__).parent.parent.parent
env_path = project_root / '.env'
load_dotenv(dotenv_path=env_path)

# Add backend directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from services.interview_service import get_interview_service


# Test cases with varying quality levels
TEST_CASES = [
    {
        "name": "Test 1: Excellent STAR Answer",
        "role": "Software Engineer",
        "question": "Tell me about a time when you had to debug a critical production issue.",
        "answer": "At my previous company, we had a payment processing bug affecting 15% of transactions (Situation). As the on-call engineer, I needed to identify and fix it within 2 hours to prevent revenue loss (Task). I used our logging infrastructure to trace the issue to a race condition in our Redis cache invalidation, implemented a distributed lock using Redis SET NX, and added integration tests to prevent regression (Action). The fix was deployed in 90 minutes, recovered $50K in failed transactions, and our payment success rate improved from 85% to 99.8% (Result).",
        "expected_score_range": (8, 10)
    },
    {
        "name": "Test 2: Good Answer - Room for Improvement",
        "role": "Product Manager",
        "question": "How do you prioritize features when you have limited resources?",
        "answer": "I usually start by talking to stakeholders to understand what's most important to them. Then I look at data from analytics to see what users are actually doing. I also consider technical complexity and try to balance quick wins with long-term strategic initiatives. I create a roadmap and share it with the team for feedback.",
        "expected_score_range": (6, 8)
    },
    {
        "name": "Test 3: Average Vague Answer",
        "role": "Marketing Manager",
        "question": "Describe a successful marketing campaign you've run.",
        "answer": "I ran a social media campaign last year that did pretty well. We posted regularly on Instagram and Facebook and got good engagement. The campaign helped increase brand awareness and we saw more followers. It was a team effort and everyone contributed.",
        "expected_score_range": (4, 6)
    },
    {
        "name": "Test 4: Poor Very Short Answer",
        "role": "Sales Representative",
        "question": "How do you handle rejection from potential clients?",
        "answer": "I just move on to the next prospect.",
        "expected_score_range": (2, 4)
    },
    {
        "name": "Test 5: Off-Topic Answer",
        "role": "Data Analyst",
        "question": "What tools and techniques do you use for data visualization?",
        "answer": "I'm really passionate about machine learning and have been learning about neural networks and deep learning. I think AI is the future of data science and I'm excited to work on ML projects.",
        "expected_score_range": (2, 4)
    }
]


def print_separator():
    """Print a visual separator."""
    print("\n" + "=" * 80 + "\n")


def test_evaluation():
    """Run manual tests for answer evaluation."""
    print("Starting Interview Answer Evaluation Tests")
    print_separator()

    # Initialize service
    try:
        service = get_interview_service()
        print("[OK] Interview service initialized successfully")
    except Exception as e:
        print(f"[FAIL] Failed to initialize service: {e}")
        return False

    print_separator()

    all_tests_passed = True
    total_time = 0

    # Run each test case
    for i, test_case in enumerate(TEST_CASES, 1):
        print(f"{test_case['name']}")
        print(f"Role: {test_case['role']}")
        print(f"Question: {test_case['question']}")
        print(f"Answer: {test_case['answer']}")
        print()

        # Measure evaluation time
        start_time = time.time()

        try:
            result = service.evaluate_answer(
                question=test_case['question'],
                user_answer=test_case['answer'],
                role=test_case['role']
            )

            elapsed_time = time.time() - start_time
            total_time += elapsed_time

            # Check if evaluation succeeded
            if not result.get('success'):
                print(f"[FAIL] Evaluation failed: {result.get('error', 'Unknown error')}")
                all_tests_passed = False
                print_separator()
                continue

            evaluation = result['evaluation']

            # Display results
            print(f"Response Time: {elapsed_time:.2f}s")
            print(f"Score: {evaluation['score']}/10")
            print()

            print("Strengths:")
            for strength in evaluation['strengths']:
                print(f"  - {strength}")
            print()

            print("Improvements:")
            for improvement in evaluation['improvements']:
                print(f"  - {improvement}")
            print()

            print("Revised Example:")
            print(f"  {evaluation['revised_example']}")
            print()

            # Validate response structure
            checks = []

            # Check score range
            min_score, max_score = test_case['expected_score_range']
            score_in_range = min_score <= evaluation['score'] <= max_score
            checks.append(("Score in expected range", score_in_range))

            # Check strengths exist and are non-empty
            has_strengths = len(evaluation.get('strengths', [])) >= 1
            checks.append(("Has strengths", has_strengths))

            # Check improvements exist and are non-empty
            has_improvements = len(evaluation.get('improvements', [])) >= 1
            checks.append(("Has improvements", has_improvements))

            # Check revised example exists
            has_revised = bool(evaluation.get('revised_example', '').strip())
            checks.append(("Has revised example", has_revised))

            # Check response time < 5 seconds
            fast_enough = elapsed_time < 5.0
            checks.append(("Response time < 5s", fast_enough))

            # Print validation results
            print("Validation:")
            for check_name, passed in checks:
                symbol = "[OK]" if passed else "[FAIL]"
                print(f"  {symbol} {check_name}")

            # Overall test result
            test_passed = all(passed for _, passed in checks)
            if test_passed:
                print("\n[OK] Test PASSED")
            else:
                print("\n[FAIL] Test FAILED")
                all_tests_passed = False

        except Exception as e:
            print(f"[FAIL] Exception during evaluation: {e}")
            all_tests_passed = False

        print_separator()

    # Summary
    avg_time = total_time / len(TEST_CASES) if TEST_CASES else 0
    print(f"Average Response Time: {avg_time:.2f}s")
    print(f"Total Tests: {len(TEST_CASES)}")

    if all_tests_passed:
        print("\n[SUCCESS] ALL TESTS PASSED")
    else:
        print("\n[FAILURE] SOME TESTS FAILED")

    return all_tests_passed


if __name__ == "__main__":
    success = test_evaluation()
    sys.exit(0 if success else 1)
