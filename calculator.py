#!/usr/bin/env python3
"""A simple Python calculator supporting basic arithmetic operations."""


def add(a: float, b: float) -> float:
    """Return the sum of a and b."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Return a minus b."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Return the product of a and b."""
    return a * b


def divide(a: float, b: float) -> float:
    """Return a divided by b. Raises ZeroDivisionError if b is 0."""
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b


def get_number(prompt: str) -> float:
    """Prompt the user for a number and return it. Repeats until valid input."""
    while True:
        try:
            return float(input(prompt).strip())
        except ValueError:
            print("Invalid input. Please enter a number.")


def main() -> None:
    operations = {
        "+": add,
        "-": subtract,
        "*": multiply,
        "/": divide,
    }

    print("Python Calculator")
    print("Operations: + - * /")
    print("Enter 'q' to quit.\n")

    while True:
        try:
            choice = input("Enter operation (+, -, *, /): ").strip().lower()
            if choice == "q":
                print("Goodbye!")
                break
            if choice not in operations:
                print("Unknown operation. Use +, -, *, or /.")
                continue

            num1 = get_number("Enter first number: ")
            num2 = get_number("Enter second number: ")
            result = operations[choice](num1, num2)
            print(f"Result: {num1} {choice} {num2} = {result}\n")
        except ZeroDivisionError as e:
            print(f"Error: {e}\n")
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break


if __name__ == "__main__":
    main()
