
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
    """Returns the quotient of two numbers. Handles division by zero."""
    if b == 0:
        raise ValueError("Division by zero is not allowed.")
    return a / b

def get_number(prompt):
    """Prompts the user for a number and handles invalid inputs."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a valid number.")

def main():
    """Main function to run the calculator."""
    print("Welcome to the Simple Calculator!")
    print("Select an operation:")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    while True:
        try:
            choice = int(input("Enter your choice (1-5): "))
            if choice == 5:
                print("Thank you for using the calculator. Goodbye!")
                break
            elif choice in [1, 2, 3, 4]:
                num1 = get_number("Enter the first number: ")
                num2 = get_number("Enter the second number: ")

                if choice == 1:
                    result = add(num1, num2)
                    operation = "addition"
                elif choice == 2:
                    result = subtract(num1, num2)
                    operation = "subtraction"
                elif choice == 3:
                    result = multiply(num1, num2)
                    operation = "multiplication"
                elif choice == 4:
                    result = divide(num1, num2)
                    operation = "division"

                print(f"The result of {operation} is: {result}")
            else:
                print("Invalid choice. Please select a number between 1 and 5.")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
