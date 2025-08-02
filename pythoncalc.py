# A simple Python program for a basic calculator.

# This function performs the calculation based on the operator.
def calculate(num1, num2, operator):
    """
    Performs a mathematical operation on two numbers.

    Args:
        num1 (float): The first number.
        num2 (float): The second number.
        operator (str): The mathematical operator (+, -, *, /).

    Returns:
        float or str: The result of the operation or an error message.
    """
    if operator == '+':
        return num1 + num2
    elif operator == '-':
        return num1 - num2
    elif operator == '*':
        return num1 * num2
    elif operator == '/':
        # Handle division by zero
        if num2 != 0:
            return num1 / num2
        else:
            return "Error: Division by zero is not allowed."
    else:
        return "Error: Invalid operator. Please use +, -, *, or /."


# Main part of the program
if __name__ == "__main__":
    print("Welcome to the Basic Python Calculator!")
    print("---------------------------------------")

    # Use a try-except block to handle potential non-numeric input
    try:
        # Get the first number from the user
        num1_str = input("Enter the first number: ")
        num1 = float(num1_str)

        # Get the operator from the user
        operator = input("Enter an operator (+, -, *, /): ")

        # Get the second number from the user
        num2_str = input("Enter the second number: ")
        num2 = float(num2_str)

        # Perform the calculation
        result = calculate(num1, num2, operator)

        # Print the formatted result
        # Check if the result is a number or an error string
        if isinstance(result, (int, float)):
            print(f"Result: {num1} {operator} {num2} = {result}")
        else:
            print(result)

    except ValueError:
        print("Error: Invalid input. Please enter valid numbers.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

