"""Command-line interface for the basic calculator.

Run an interactive loop that asks for two numbers and an operation, prints
the result, and repeats until the user chooses to quit.
"""

from __future__ import annotations

from . import operations

# Maps the menu choice and symbol to the function that performs it.
OPERATIONS = {
    "1": ("+", operations.add),
    "2": ("-", operations.subtract),
    "3": ("*", operations.multiply),
    "4": ("/", operations.divide),
    "5": ("**", operations.power),
    "6": ("%", operations.modulo),
}

MENU = """
====== Basic Calculator ======
1. Add        (+)
2. Subtract   (-)
3. Multiply   (*)
4. Divide     (/)
5. Power      (**)
6. Modulo     (%)
q. Quit
==============================="""


def read_number(prompt: str) -> float:
    """Prompt until the user enters a valid number, then return it."""
    while True:
        raw = input(prompt).strip()
        try:
            return float(raw)
        except ValueError:
            print(f"  '{raw}' is not a valid number. Please try again.")


def run() -> None:
    """Start the interactive calculator loop."""
    print("Welcome to the Basic Calculator!")
    while True:
        print(MENU)
        choice = input("Choose an operation (1-6) or 'q' to quit: ").strip().lower()

        if choice in ("q", "quit", "exit"):
            print("Goodbye!")
            break

        if choice not in OPERATIONS:
            print("  Invalid choice. Please pick a number from the menu.")
            continue

        symbol, func = OPERATIONS[choice]
        a = read_number("Enter the first number:  ")
        b = read_number("Enter the second number: ")

        try:
            result = func(a, b)
        except ZeroDivisionError as exc:
            print(f"  Error: {exc}")
            continue

        print(f"\nResult: {a} {symbol} {b} = {result}")


if __name__ == "__main__":
    run()
