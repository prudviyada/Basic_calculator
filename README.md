# Basic Calculator

A simple, beginner-friendly command-line calculator written in Python.

It supports the everyday arithmetic operations and is organized like a real
Python project — with a reusable package, tests, and packaging metadata — so
it is easy to read, run, and build on.

## Features

- ➕ Addition
- ➖ Subtraction
- ✖️ Multiplication
- ➗ Division (with a friendly divide-by-zero message)
- 🔢 Power / exponentiation
- 🧮 Modulo (remainder)
- Interactive menu that keeps running until you choose to quit
- Input validation so a typo doesn't crash the program
- Uses only the Python standard library — no dependencies to install

## Project structure

```
Basic_calculator/
├── calculator/             # The calculator package
│   ├── __init__.py         # Exposes the public functions
│   ├── operations.py       # Core arithmetic functions
│   └── cli.py              # Interactive command-line interface
├── tests/                  # Unit tests
│   └── test_operations.py
├── main.py                 # Entry point (python main.py)
├── pyproject.toml          # Project metadata & packaging
├── requirements-dev.txt    # Development dependencies (pytest)
├── .gitignore
├── LICENSE
└── README.md
```

## Requirements

- Python 3.10 or newer

## Getting started

Clone the repository and move into it:

```bash
git clone https://github.com/prudviyada/basic_calculator.git
cd basic_calculator
```

## Running the calculator

```bash
python main.py
```

You'll see a menu like this:

```
====== Basic Calculator ======
1. Add        (+)
2. Subtract   (-)
3. Multiply   (*)
4. Divide     (/)
5. Power      (**)
6. Modulo     (%)
q. Quit
===============================
Choose an operation (1-6) or 'q' to quit: 1
Enter the first number:  10
Enter the second number: 5

Result: 10.0 + 5.0 = 15.0
```

## Using it as a library

The arithmetic functions can be imported and used in your own code:

```python
from calculator import add, divide

print(add(2, 3))        # 5
print(divide(10, 4))    # 2.5
```

## Running the tests

The tests use Python's built-in `unittest`, so no installation is required:

```bash
python -m unittest discover -s tests -v
```

Or, if you prefer `pytest`:

```bash
pip install -r requirements-dev.txt
pytest -v
```

## License

This project is licensed under the [MIT License](LICENSE).
