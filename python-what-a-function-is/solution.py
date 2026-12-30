from collections.abc import Callable
from typing import Any


def is_even(n: int) -> bool:
    """
    Return True if n is even, False otherwise.
    """
    pass
    if n%2 == 0:
        return True

    else:
        return False


def greet_formal(name: str, title: str) -> str:
    """
    Return a greeting string in the exact form:
      "Good day, {title} {name}."
    Example: greet_formal("Smith", "Dr.") -> "Good day, Dr. Smith."
    """
    pass
    return f"Good day, {title} {name}."


def apply_twice(func: Callable[..., Any], value: int) -> Any:
    """
    Call `func` on `value`, then call `func` again on the result
    of that first call. Return the final result.
    Example: apply_twice(lambda x: x + 1, 5) -> 7
    """
    pass
    result = func(value)

    result = func(result)
    return result
