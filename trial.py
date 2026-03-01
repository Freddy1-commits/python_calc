# ============================================
#   PYTHON ADVANCED CALCULATOR
#   Project by: Onisuru Onome
# ============================================

import math  # gives us sqrt, power, etc.


# ── OPERATIONS ──────────────────────────────
# Each operation is its own function.
# This is called "modular programming" —
# each function does ONE job only.

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Cannot divide by zero!"
    return a / b

def modulus(a, b):
    """Returns the remainder after division. e.g. 10 % 3 = 1"""
    if b == 0:
        return "Error: Cannot divide by zero!"
    return a % b

def power(a, b):
    """Raises a to the power of b. e.g. 2^3 = 8"""
    return math.pow(a, b)

def square_root(a):
    """Returns square root of a. e.g. √16 = 4"""
    if a < 0:
        return "Error: Cannot find square root of a negative number!"
    return math.sqrt(a)


# ── INPUT HELPER ────────────────────────────
# This function safely gets a number from the user.
# If they type something that's not a number, it
# asks them again instead of crashing.

def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("  ⚠️  Invalid input! Please enter a number.\n")


# ── DISPLAY MENU ────────────────────────────
def show_menu():
    print("\n" + "=" * 40)
    print("       🧮 ADVANCED CALCULATOR")
    print("=" * 40)
    print("  1.  Addition          ( + )")
    print("  2.  Subtraction       ( - )")
    print("  3.  Multiplication    ( × )")
    print("  4.  Division          ( ÷ )")
    print("  5.  Modulus           ( % )")
    print("  6.  Power             ( ^ )")
    print("  7.  Square Root       ( √ )")
    print("  0.  Exit")
    print("=" * 40)


# ── MAIN PROGRAM ────────────────────────────
# This is where everything runs.
# The `while True` loop keeps the calculator
# running until the user chooses to exit.

def main():
    print("\n  Welcome to Onome's Advanced Calculator!")

    while True:
        show_menu()

        choice = input("\n  Enter your choice (0-7): ").strip()

        # Exit
        if choice == "0":
            print("\n  👋 Thanks for using the calculator. Goodbye!\n")
            break

        # Square root only needs ONE number
        elif choice == "7":
            a = get_number("  Enter a number: ")
            result = square_root(a)
            print(f"\n  ✅ √{a} = {result}")

        # All other operations need TWO numbers
        elif choice in ["1", "2", "3", "4", "5", "6"]:
            a = get_number("  Enter first number:  ")
            b = get_number("  Enter second number: ")

            if choice == "1":
                result = add(a, b)
                symbol = "+"
            elif choice == "2":
                result = subtract(a, b)
                symbol = "-"
            elif choice == "3":
                result = multiply(a, b)
                symbol = "×"
            elif choice == "4":
                result = divide(a, b)
                symbol = "÷"
            elif choice == "5":
                result = modulus(a, b)
                symbol = "%"
            elif choice == "6":
                result = power(a, b)
                symbol = "^"

            print(f"\n  ✅ {a} {symbol} {b} = {result}")

        else:
            print("\n  ❌ Invalid choice! Please enter a number between 0 and 7.")

        input("\n  Press Enter to continue...")


# ── ENTRY POINT ─────────────────────────────
# This line means: only run main() if this file
# is run directly (not imported by another file).
# This is a Python best practice.

if __name__ == "__main__":
    main()