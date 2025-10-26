'use client';

import { useState, useRef, useEffect } from 'react';

// Type definitions
type Message = {
  type: 'ai' | 'user' | 'feedback';
  content: string | FeedbackObject;
  timestamp: Date;
};

type FeedbackObject = {
  strengths: string[];
  improvements: string[];
  score: number;
  revised_example: string;
};

type Question = {
  id: number;
  question: string;
  category: string;
};

export default function InterviewPage() {
  // State management
  const [role, setRole] = useState('Software Engineer');
  const [industry, setIndustry] = useState('Tech');
  const [sessionId, setSessionId] = useState<string | null>(null);
  const [questions, setQuestions] = useState<Question[]>([]);
  const [currentQuestionIndex, setCurrentQuestionIndex] = useState(0);
  const [messages, setMessages] = useState<Message[]>([]);
  const [userAnswer, setUserAnswer] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [showNextButton, setShowNextButton] = useState(false);
  const [interviewStarted, setInterviewStarted] = useState(false);
  const [interviewComplete, setInterviewComplete] = useState(false);

  const chatRef = useRef<HTMLDivElement>(null);

  // Auto-scroll to bottom when messages change
  useEffect(() => {
    if (chatRef.current) {
      chatRef.current.scrollTo({
        top: chatRef.current.scrollHeight,
        behavior: 'smooth'
      });
    }
  }, [messages]);

  const handleStartInterview = async () => {
    setIsLoading(true);
    try {
      const response = await fetch('http://localhost:8000/api/interview/start', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          role,
          industry,
          num_questions: 5
        }),
      });

      if (!response.ok) {
        throw new Error('Failed to start interview');
      }

      const data = await response.json();
      setSessionId(data.session_id);
      setQuestions(data.questions);
      setCurrentQuestionIndex(0);
      setInterviewStarted(true);

      // Add first question to chat
      setMessages([
        {
          type: 'ai',
          content: data.questions[0].question,
          timestamp: new Date()
        }
      ]);
    } catch (error) {
      console.error('Error starting interview:', error);
      alert('Failed to start interview. Please try again.');
    } finally {
      setIsLoading(false);
    }
  };

  const handleSubmitAnswer = async () => {
    if (!userAnswer.trim()) {
      alert('Please provide an answer');
      return;
    }

    setIsLoading(true);
    setShowNextButton(false);

    // Add user's answer to chat
    const userMessage: Message = {
      type: 'user',
      content: userAnswer,
      timestamp: new Date()
    };
    setMessages(prev => [...prev, userMessage]);

    try {
      const response = await fetch('http://localhost:8000/api/interview/answer', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          session_id: sessionId,
          question_id: questions[currentQuestionIndex].id,
          answer: userAnswer
        }),
      });

      if (!response.ok) {
        throw new Error('Failed to submit answer');
      }

      const data = await response.json();

      // Add feedback to chat
      const feedbackMessage: Message = {
        type: 'feedback',
        content: data.feedback,
        timestamp: new Date()
      };
      setMessages(prev => [...prev, feedbackMessage]);

      // Clear answer input
      setUserAnswer('');

      // Check if interview is complete
      if (data.is_complete) {
        setInterviewComplete(true);
      } else {
        setShowNextButton(true);
      }
    } catch (error) {
      console.error('Error submitting answer:', error);
      alert('Failed to submit answer. Please try again.');
    } finally {
      setIsLoading(false);
    }
  };

  const handleNextQuestion = () => {
    const nextIndex = currentQuestionIndex + 1;
    setCurrentQuestionIndex(nextIndex);
    setShowNextButton(false);

    // Add next question to chat
    const nextMessage: Message = {
      type: 'ai',
      content: questions[nextIndex].question,
      timestamp: new Date()
    };
    setMessages(prev => [...prev, nextMessage]);
  };

  const handleViewSummary = () => {
    window.location.href = `/interview/summary?session_id=${sessionId}`;
  };

  // Role selection form (not started)
  if (!interviewStarted) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 p-8">
        <div className="max-w-2xl mx-auto">
          <h1 className="text-4xl font-bold text-gray-900 mb-8 text-center">
            AI Mock Interviewer
          </h1>

          <div className="bg-white rounded-lg shadow-lg p-8">
            <div className="space-y-6">
              <div>
                <label htmlFor="role" className="block text-sm font-medium text-gray-700 mb-2">
                  Select Role
                </label>
                <select
                  id="role"
                  value={role}
                  onChange={(e) => setRole(e.target.value)}
                  className="w-full px-4 py-2 border border-gray-300 rounded-md focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                >
                  <option value="Software Engineer">Software Engineer</option>
                  <option value="Marketing Manager">Marketing Manager</option>
                  <option value="Sales Rep">Sales Rep</option>
                  <option value="Data Analyst">Data Analyst</option>
                  <option value="Product Manager">Product Manager</option>
                </select>
              </div>

              <div>
                <label htmlFor="industry" className="block text-sm font-medium text-gray-700 mb-2">
                  Select Industry
                </label>
                <select
                  id="industry"
                  value={industry}
                  onChange={(e) => setIndustry(e.target.value)}
                  className="w-full px-4 py-2 border border-gray-300 rounded-md focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                >
                  <option value="Tech">Tech</option>
                  <option value="Finance">Finance</option>
                  <option value="Healthcare">Healthcare</option>
                  <option value="Retail">Retail</option>
                  <option value="Education">Education</option>
                </select>
              </div>

              <button
                onClick={handleStartInterview}
                disabled={isLoading}
                className="w-full bg-blue-600 text-white py-3 px-6 rounded-md hover:bg-blue-700 focus:ring-4 focus:ring-blue-300 disabled:bg-gray-400 disabled:cursor-not-allowed transition-colors font-semibold"
              >
                {isLoading ? 'Starting Interview...' : 'Start Interview'}
              </button>
            </div>
          </div>
        </div>
      </div>
    );
  }

  // Chat interface (interview started)
  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 p-8">
      <div className="max-w-4xl mx-auto">
        <div className="bg-white rounded-lg shadow-lg overflow-hidden">
          {/* Header with question counter */}
          <div className="bg-blue-600 text-white p-4">
            <h1 className="text-2xl font-bold">AI Mock Interviewer</h1>
            <p className="text-blue-100 mt-1">
              Question {currentQuestionIndex + 1} of {questions.length}
            </p>
          </div>

          {/* Chat container */}
          <div
            ref={chatRef}
            className="h-[500px] overflow-y-auto p-6 space-y-4 bg-gray-50"
          >
            {messages.map((msg, idx) => (
              <div key={idx} className={msg.type === 'user' ? 'flex justify-end' : 'flex justify-start'}>
                <div
                  className={`max-w-[75%] rounded-lg p-4 ${
                    msg.type === 'user'
                      ? 'bg-blue-500 text-white'
                      : 'bg-gray-200 text-gray-900'
                  }`}
                >
                  {msg.type === 'feedback' ? (
                    <div className="space-y-3">
                      <div className="font-semibold text-lg">Feedback</div>
                      <div>
                        <div className="font-medium mb-1">Score: {(msg.content as FeedbackObject).score}/10</div>
                      </div>
                      <div>
                        <div className="font-medium mb-1">Strengths:</div>
                        <ul className="list-disc list-inside space-y-1">
                          {(msg.content as FeedbackObject).strengths.map((s, i) => (
                            <li key={i}>{s}</li>
                          ))}
                        </ul>
                      </div>
                      <div>
                        <div className="font-medium mb-1">Areas for Improvement:</div>
                        <ul className="list-disc list-inside space-y-1">
                          {(msg.content as FeedbackObject).improvements.map((imp, i) => (
                            <li key={i}>{imp}</li>
                          ))}
                        </ul>
                      </div>
                      <details className="mt-2">
                        <summary className="font-medium cursor-pointer hover:text-blue-600">
                          View Revised Example
                        </summary>
                        <p className="mt-2 text-sm whitespace-pre-wrap">
                          {(msg.content as FeedbackObject).revised_example}
                        </p>
                      </details>
                    </div>
                  ) : (
                    <div className="whitespace-pre-wrap">{msg.content as string}</div>
                  )}
                </div>
              </div>
            ))}
          </div>

          {/* Input area */}
          {!interviewComplete && (
            <div className="p-6 border-t border-gray-200 bg-white">
              <textarea
                value={userAnswer}
                onChange={(e) => setUserAnswer(e.target.value)}
                placeholder="Type your answer here..."
                rows={4}
                disabled={isLoading || showNextButton}
                className="w-full px-4 py-2 border border-gray-300 rounded-md focus:ring-2 focus:ring-blue-500 focus:border-transparent resize-none disabled:bg-gray-100 disabled:cursor-not-allowed"
              />

              <div className="flex gap-3 mt-4">
                {!showNextButton ? (
                  <button
                    onClick={handleSubmitAnswer}
                    disabled={isLoading || !userAnswer.trim()}
                    className="flex-1 bg-blue-600 text-white py-3 px-6 rounded-md hover:bg-blue-700 focus:ring-4 focus:ring-blue-300 disabled:bg-gray-400 disabled:cursor-not-allowed transition-colors font-semibold flex items-center justify-center"
                  >
                    {isLoading ? (
                      <>
                        <svg className="animate-spin -ml-1 mr-3 h-5 w-5 text-white" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
                          <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
                          <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
                        </svg>
                        Evaluating...
                      </>
                    ) : (
                      'Submit Answer'
                    )}
                  </button>
                ) : (
                  <button
                    onClick={handleNextQuestion}
                    className="flex-1 bg-green-600 text-white py-3 px-6 rounded-md hover:bg-green-700 focus:ring-4 focus:ring-green-300 transition-colors font-semibold"
                  >
                    Next Question
                  </button>
                )}
              </div>
            </div>
          )}

          {/* Interview complete */}
          {interviewComplete && (
            <div className="p-6 border-t border-gray-200 bg-white text-center">
              <h2 className="text-2xl font-bold text-gray-900 mb-4">
                Interview Complete!
              </h2>
              <p className="text-gray-600 mb-6">
                Great job! You&apos;ve completed all questions. View your summary to see your performance.
              </p>
              <button
                onClick={handleViewSummary}
                className="bg-blue-600 text-white py-3 px-8 rounded-md hover:bg-blue-700 focus:ring-4 focus:ring-blue-300 transition-colors font-semibold"
              >
                View Summary
              </button>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}