"""Core arithmetic operations for the basic calculator.

Each function takes two numbers (``int`` or ``float``) and returns the
result of the operation. Keeping the math here, separate from any input or
output handling, makes the logic easy to test and reuse.
"""

from __future__ import annotations

Number = float | int


def add(a: Number, b: Number) -> Number:
    """Return the sum of ``a`` and ``b``."""
    return a + b


def subtract(a: Number, b: Number) -> Number:
    """Return ``a`` minus ``b``."""
    return a - b


def multiply(a: Number, b: Number) -> Number:
    """Return the product of ``a`` and ``b``."""
    return a * b


def divide(a: Number, b: Number) -> float:
    """Return ``a`` divided by ``b``.

    Raises:
        ZeroDivisionError: If ``b`` is zero.
    """
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b


def power(a: Number, b: Number) -> Number:
    """Return ``a`` raised to the power of ``b``."""
    return a ** b


def modulo(a: Number, b: Number) -> Number:
    """Return the remainder of ``a`` divided by ``b``.

    Raises:
        ZeroDivisionError: If ``b`` is zero.
    """
    if b == 0:
        raise ZeroDivisionError("Cannot take modulo by zero.")
    return a % b
