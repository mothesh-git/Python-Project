# ============================================
#         Simple Calculator in Python
#         Beginner-Friendly Project
# ============================================

def add(a, b):
    """Returns the sum of two numbers."""
    return a + b

def subtract(a, b):
    """Returns the difference of two numbers."""
    return a - b

def multiply(a, b):
    """Returns the product of two numbers."""
    return a * b

def divide(a, b):
    """Returns the division of two numbers. Handles division by zero."""
    if b == 0:
        return "Error: Cannot divide by zero!"
    return a / b


def get_number(prompt):
    """Keeps asking the user until a valid number is entered."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("  ⚠  That doesn't look like a number. Please try again.\n")


def calculator():
    print("=" * 40)
    print("       Welcome to Simple Calculator")
    print("=" * 40)

    while True:
        # Display menu
        print("\nChoose an operation:")
        print("  1. Addition       (+)")
        print("  2. Subtraction    (-)")
        print("  3. Multiplication (*)")
        print("  4. Division       (/)")
        print("  5. Exit")
        print("-" * 40)

        choice = input("Enter your choice (1-5): ").strip()

        # Exit condition
        if choice == "5":
            print("\nThank you for using Simple Calculator. Goodbye! 👋")
            break

        # Validate menu choice
        if choice not in ("1", "2", "3", "4"):
            print("  ⚠  Invalid choice. Please enter a number between 1 and 5.")
            continue

        # Get numbers from user
        num1 = get_number("Enter the first number  : ")
        num2 = get_number("Enter the second number : ")

        # Perform the selected operation
        if choice == "1":
            operation = "Addition"
            result = add(num1, num2)
            symbol = "+"
        elif choice == "2":
            operation = "Subtraction"
            result = subtract(num1, num2)
            symbol = "-"
        elif choice == "3":
            operation = "Multiplication"
            result = multiply(num1, num2)
            symbol = "*"
        elif choice == "4":
            operation = "Division"
            result = divide(num1, num2)
            symbol = "/"

        # Display result
        print("\n" + "=" * 40)
        print(f"  Operation : {operation}")
        print(f"  {num1} {symbol} {num2} = {result}")
        print("=" * 40)

        # Ask if user wants to continue
        again = input("\nDo you want to perform another calculation? (yes/no): ").strip().lower()
        if again not in ("yes", "y"):
            print("\nThank you for using Simple Calculator. Goodbye! 👋")
            break


# Entry point
if __name__ == "__main__":
    calculator()