import sys
import time

def add(x, y):
    """Adds two numbers."""
    return x + y

def subtract(x, y):
    """Subtracts the second number from the first."""
    return x - y

def multiply(x, y):
    """Multiplies two numbers."""
    return x * y

def divide(x, y):
    """Divides the first number by the second. Handles division by zero."""
    if y == 0:
        raise ZeroDivisionError("Error: Division by zero is not allowed.")
    return x / y

def calculator():
    """Main function to run the interactive calculator."""
    print("Welcome to the Professional Python Calculator!")
    print("---------------------------------------------")

    while True:
        # Display operation options to the user
        print("\nPlease select an operation:")
        print("1. Add (+)")
        print("2. Subtract (-)")
        print("3. Multiply (*)")
        print("4. Divide (/)")
        print("5. Quit (q)")

        choice = input("Enter choice (1/2/3/4/q): ")

        if choice.lower() == 'q':
            print("\nThank you for using the calculator. Goodbye!")
            time.sleep(1)
            sys.exit()

        if choice in ('1', '2', '3', '4'):
            try:
                # Get the first number
                num1_str = input("Enter first number: ")
                num1 = float(num1_str)

                # Get the second number
                num2_str = input("Enter second number: ")
                num2 = float(num2_str)

            except ValueError:
                print("Invalid input. Please enter valid numerical values.")
                continue  # Skip to the next iteration of the loop

            result = None
            operation = None

            if choice == '1':
                result = add(num1, num2)
                operation = '+'
            elif choice == '2':
                result = subtract(num1, num2)
                operation = '-'
            elif choice == '3':
                result = multiply(num1, num2)
                operation = '*'
            elif choice == '4':
                try:
                    result = divide(num1, num2)
                    operation = '/'
                except ZeroDivisionError as e:
                    print(e)
                    continue

            # Display the result
            if result is not None:
                print(f"\nResult: {num1} {operation} {num2} = {result}")
                print("---------------------------------------------")

        else:
            print("Invalid choice. Please enter 1, 2, 3, 4, or 'q'.")

if __name__ == "__main__":
    calculator()