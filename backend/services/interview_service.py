"""
Interview Service for Question Generation and Answer Evaluation using Claude AI.

This service generates role-specific interview questions and evaluates candidate
answers using Anthropic's Claude AI with error handling and validation.
"""

import os
import json
from typing import Dict, List, Optional
import anthropic

from .retry_utils import retry_with_exponential_backoff


# Answer evaluation prompt template
ANSWER_EVALUATION_PROMPT = """You are an experienced interview coach with expertise in providing constructive, actionable feedback to help candidates improve their interview performance.

Evaluate the following interview answer and provide detailed, encouraging feedback.

**Interview Context:**
Role: {role}
Question: {question}
Candidate's Answer: {user_answer}

**Evaluation Criteria:**
Analyze the answer considering:
1. **Relevance**: Does the answer directly address the question asked?
2. **Structure**: For behavioral questions, does it follow STAR format (Situation, Task, Action, Result)?
3. **Specificity**: Are there concrete examples, numbers, or specific details?
4. **Clarity**: Is the answer well-organized and easy to understand?
5. **Confidence**: Does the answer demonstrate competence without being arrogant?

**Edge Case Handling:**
- If answer is very short (<20 words): Provide feedback on lack of detail and examples
- If answer is off-topic: Gently redirect to the actual question
- If answer is "I don't know" or similar: Suggest frameworks for approaching the question even without direct experience

Return a JSON object with EXACTLY this structure:
{{
  "strengths": [
    "Specific strength 1 (what they did well)",
    "Specific strength 2 (another positive aspect)"
  ],
  "improvements": [
    "Specific, actionable suggestion 1 (how to improve)",
    "Specific, actionable suggestion 2 (another area to enhance)"
  ],
  "score": 7,  // Integer from 0-10 where 0=poor, 5=average, 10=excellent
  "revised_example": "Here's a stronger version of your answer: [Provide a complete, improved answer that demonstrates the improvements suggested. Make it realistic and specific to the question and role.]"
}}

**Tone Guidelines:**
- Be constructive and encouraging, never harsh or demeaning
- Focus on specific, actionable improvements rather than generic advice
- Acknowledge what the candidate did well before suggesting improvements
- Make the revised_example realistic and achievable, not perfect
- Use "you could" or "consider" rather than "you should" or "you must"

**Scoring Guidelines:**
- 9-10: Excellent answer with STAR structure, specific details, and clear impact
- 7-8: Good answer with most elements but room for improvement
- 5-6: Average answer that addresses question but lacks detail or structure
- 3-4: Weak answer that is vague, off-topic, or very short
- 0-2: Poor answer that doesn't address the question or shows lack of understanding
"""

# Question generation prompt template
QUESTION_GENERATION_PROMPT = """You are an experienced technical recruiter and hiring manager with expertise across multiple industries.

Generate {num_questions} realistic interview questions for a {role} position in the {industry} industry.

Requirements:
- Include a balanced mix of question types:
  * Behavioral (STAR method - Situation, Task, Action, Result): ~40% of questions
  * Technical (role-specific skills and knowledge): ~40% of questions
  * Situational (hypothetical problem-solving scenarios): ~20% of questions
- Questions should be realistic and commonly asked in actual interviews for this role
- Difficulty should be appropriate for mid-level candidates
- Each question should allow for detailed, thoughtful answers (not yes/no questions)
- Questions should be specific to the {role} role, not generic

Return a JSON array with EXACTLY this structure:
[
  {{
    "id": 1,
    "question": "Tell me about a time when you had to overcome a significant challenge in your role as a {role}. How did you approach it?",
    "category": "behavioral"
  }},
  {{
    "id": 2,
    "question": "How would you approach [specific technical challenge relevant to {role}]?",
    "category": "technical"
  }},
  {{
    "id": 3,
    "question": "Imagine you are faced with [hypothetical scenario]. What would you do?",
    "category": "situational"
  }}
]

Generate exactly {num_questions} questions (minimum 5, maximum 10).
Ensure questions are diverse and cover different aspects of the {role} role.
"""


class InterviewService:
    """Singleton service for Claude AI interview question generation and answer evaluation."""

    _instance: Optional['InterviewService'] = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self):
        """Initialize Anthropic client."""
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

        self._initialized = True

    def _validate_questions_response(self, questions: List[Dict]) -> bool:
        """
        Validate that questions response contains required fields and meets minimum count.

        Args:
            questions: List of question dictionaries

        Returns:
            True if validation passes, False otherwise
        """
        # Check minimum count
        if not isinstance(questions, list) or len(questions) < 5:
            return False

        # Validate each question has required fields
        required_fields = ['id', 'question', 'category']
        valid_categories = ['behavioral', 'technical', 'situational']

        for q in questions:
            if not isinstance(q, dict):
                return False

            # Check required fields
            for field in required_fields:
                if field not in q:
                    return False

            # Validate category
            if q['category'] not in valid_categories:
                return False

            # Validate question is non-empty string
            if not isinstance(q['question'], str) or not q['question'].strip():
                return False

        return True

    def _validate_evaluation_response(self, evaluation: Dict) -> bool:
        """
        Validate that evaluation response contains required fields with correct types.

        Args:
            evaluation: Evaluation dictionary from Claude API

        Returns:
            True if validation passes, False otherwise
        """
        if not isinstance(evaluation, dict):
            return False

        # Check required fields exist
        required_fields = ['strengths', 'improvements', 'score', 'revised_example']
        for field in required_fields:
            if field not in evaluation:
                return False

        # Validate strengths and improvements are lists of strings
        if not isinstance(evaluation['strengths'], list) or len(evaluation['strengths']) < 1:
            return False
        if not isinstance(evaluation['improvements'], list) or len(evaluation['improvements']) < 1:
            return False

        for item in evaluation['strengths'] + evaluation['improvements']:
            if not isinstance(item, str) or not item.strip():
                return False

        # Validate score is integer between 0-10
        if not isinstance(evaluation['score'], int) or not (0 <= evaluation['score'] <= 10):
            return False

        # Validate revised_example is non-empty string
        if not isinstance(evaluation['revised_example'], str) or not evaluation['revised_example'].strip():
            return False

        return True

    def _call_claude_api(self, role: str, industry: str, num_questions: int) -> List[Dict]:
        """
        Call Claude API to generate interview questions with retry logic.

        Args:
            role: Job role (e.g., "Software Engineer")
            industry: Industry (e.g., "Tech", "Finance")
            num_questions: Number of questions to generate (5-10)

        Returns:
            List of question dictionaries

        Raises:
            Exception: If API call fails after all retries
        """
        prompt = QUESTION_GENERATION_PROMPT.format(
            num_questions=num_questions,
            role=role,
            industry=industry
        )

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
            questions = json.loads(response_text)

            # Validate response structure
            if not self._validate_questions_response(questions):
                raise ValueError("Invalid or incomplete questions from Claude API")

            return questions

        # Use shared retry utility
        return retry_with_exponential_backoff(make_api_call)

    def evaluate_answer(self, question: str, user_answer: str, role: str) -> Dict:
        """
        Evaluate a candidate's interview answer using Claude AI.

        Args:
            question: The interview question asked
            user_answer: The candidate's answer to evaluate
            role: Job role for context (e.g., "Software Engineer")

        Returns:
            Dictionary with success status and evaluation feedback:
            {
                "success": true,
                "evaluation": {
                    "strengths": ["strength 1", "strength 2"],
                    "improvements": ["improvement 1", "improvement 2"],
                    "score": 7,
                    "revised_example": "Improved answer example..."
                }
            }

            Or error response:
            {
                "success": false,
                "error": "Error description"
            }
        """
        try:
            # Validate input parameters
            if not question or not isinstance(question, str):
                return {
                    "success": False,
                    "error": "Question is required and must be a string"
                }

            if not user_answer or not isinstance(user_answer, str):
                return {
                    "success": False,
                    "error": "User answer is required and must be a string"
                }

            if not role or not isinstance(role, str):
                return {
                    "success": False,
                    "error": "Role is required and must be a string"
                }

            # Format evaluation prompt
            prompt = ANSWER_EVALUATION_PROMPT.format(
                role=role,
                question=question,
                user_answer=user_answer
            )

            # Define API call function for retry utility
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

                # Clean response - extract JSON if wrapped in markdown
                if '```json' in response_text:
                    start = response_text.find('```json') + 7
                    end = response_text.find('```', start)
                    response_text = response_text[start:end].strip()
                elif '```' in response_text:
                    start = response_text.find('```') + 3
                    end = response_text.find('```', start)
                    response_text = response_text[start:end].strip()

                # Parse JSON response (strict=False allows control characters)
                evaluation = json.loads(response_text, strict=False)

                # Validate response structure
                if not self._validate_evaluation_response(evaluation):
                    raise ValueError("Invalid or incomplete evaluation from Claude API")

                return evaluation

            # Call API with shared retry utility
            evaluation = retry_with_exponential_backoff(make_api_call)

            return {
                "success": True,
                "evaluation": evaluation
            }

        except anthropic.AuthenticationError:
            return {
                "success": False,
                "error": "Invalid Claude API key. Please check CLAUDE_API_KEY environment variable."
            }

        except Exception as e:
            error_message = str(e)

            # Log error for debugging
            print(f"[ERROR] Interview answer evaluation failed: {error_message}")

            return {
                "success": False,
                "error": "Answer evaluation failed"
            }

    def generate_questions(self, role: str, industry: str, num_questions: int = 7) -> Dict:
        """
        Generate role-specific interview questions using Claude AI.

        Args:
            role: Job role (e.g., "Software Engineer", "Sales Representative")
            industry: Industry (e.g., "Tech", "SaaS", "Finance")
            num_questions: Number of questions to generate (default: 7, range: 5-10)

        Returns:
            Dictionary with success status and questions:
            {
                "success": true,
                "questions": [
                    {
                        "id": 1,
                        "question": "...",
                        "category": "behavioral"
                    }
                ]
            }

            Or error response:
            {
                "success": false,
                "error": "Error description"
            }
        """
        try:
            # Validate input parameters
            if not role or not isinstance(role, str):
                return {
                    "success": False,
                    "error": "Role is required and must be a string"
                }

            if not industry or not isinstance(industry, str):
                return {
                    "success": False,
                    "error": "Industry is required and must be a string"
                }

            # Clamp num_questions to valid range
            num_questions = max(5, min(10, num_questions))

            # Call Claude API with retry logic
            questions = self._call_claude_api(role, industry, num_questions)

            return {
                "success": True,
                "questions": questions
            }

        except anthropic.AuthenticationError:
            return {
                "success": False,
                "error": "Invalid Claude API key. Please check CLAUDE_API_KEY environment variable."
            }

        except Exception as e:
            error_message = str(e)

            # Log error for debugging
            print(f"[ERROR] Interview question generation failed: {error_message}")

            return {
                "success": False,
                "error": "Question generation failed"
            }


# Singleton instance getter
def get_interview_service() -> InterviewService:
    """Get the singleton Interview service instance."""
    return InterviewService()
