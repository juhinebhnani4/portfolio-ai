"""
Retry utility for external API calls with exponential backoff.

Provides reusable retry logic for services that call external APIs
like Claude AI, reducing code duplication across service modules.
"""

import time
from typing import Callable, TypeVar, List
import anthropic


T = TypeVar('T')


def retry_with_exponential_backoff(
    func: Callable[..., T],
    max_retries: int = 3,
    retry_delays: List[float] = None,
) -> T:
    """
    Execute a function with retry logic and exponential backoff.

    This decorator-style utility wraps external API calls to handle
    transient failures (rate limits, timeouts, network errors) with
    automatic retry and exponential backoff.

    Args:
        func: Function to execute with retry logic
        max_retries: Maximum number of retry attempts (default: 3)
        retry_delays: List of delays in seconds for each retry attempt.
                     Defaults to [1, 2, 4] (exponential backoff)

    Returns:
        Result from the wrapped function

    Raises:
        Exception: If all retry attempts fail, raises the last exception

    Example:
        ```python
        def call_api():
            return client.messages.create(...)

        result = retry_with_exponential_backoff(call_api)
        ```
    """
    if retry_delays is None:
        retry_delays = [1, 2, 4]  # Default exponential backoff

    last_exception = None

    for attempt in range(max_retries):
        try:
            return func()

        except anthropic.RateLimitError as e:
            last_exception = e
            if attempt < max_retries - 1:
                time.sleep(retry_delays[attempt])
                continue
            raise Exception(f"Claude API rate limit exceeded: {str(e)}")

        except anthropic.APITimeoutError as e:
            last_exception = e
            if attempt < max_retries - 1:
                time.sleep(retry_delays[attempt])
                continue
            raise Exception(f"Claude API timeout: {str(e)}")

        except anthropic.APIConnectionError as e:
            last_exception = e
            if attempt < max_retries - 1:
                time.sleep(retry_delays[attempt])
                continue
            raise Exception(f"Claude API connection error: {str(e)}")

        except Exception as e:
            # For non-retryable exceptions, check if we should retry
            # Only retry generic exceptions, not validation or JSON errors
            last_exception = e
            if attempt < max_retries - 1 and not isinstance(e, (ValueError, TypeError)):
                time.sleep(retry_delays[attempt])
                continue
            raise

    # Should not reach here, but handle edge case
    if last_exception:
        raise last_exception
    raise Exception("Retry failed after maximum attempts")
