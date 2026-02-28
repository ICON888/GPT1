"""Core application logic for beginners."""


def greet(name: str) -> str:
    """Return a friendly greeting message."""
    return f"Hello, {name}!"


def add(a: int, b: int) -> int:
    """Add two integers and return the sum."""
    return a + b


def subtract(a: int, b: int) -> int:
    """Subtract b from a and return the result."""
    return a - b


def multiply(a: int, b: int) -> int:
    """Multiply two integers and return the result."""
    return a * b


def divide(a: int, b: int) -> float:
    """Divide a by b and return the result.

    Raises:
        ValueError: If b is 0.
    """
    if b == 0:
        raise ValueError("b must not be 0")
    return a / b
