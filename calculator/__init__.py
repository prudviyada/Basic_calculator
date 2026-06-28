"""Basic Calculator package.

A small, beginner-friendly calculator that exposes the core arithmetic
operations both as importable functions and through a command-line interface.
"""

from .operations import add, subtract, multiply, divide, power, modulo

__version__ = "1.0.0"

__all__ = [
    "add",
    "subtract",
    "multiply",
    "divide",
    "power",
    "modulo",
]
