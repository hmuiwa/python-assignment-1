def main():
    """
    Main function to run the calculator program.
    """
    try:
        # Prompt the user for the first number and convert it to a float.
        num1 = float(input("Enter the first number: "))
        
        # Prompt the user for the second number and convert it to a float.
        num2 = float(input("Enter the second number: "))
        
        # Prompt the user for the mathematical operation.
        operator = input("Enter an operation (+, -, *, /): ")

        # Variable to store the result of the calculation.
        result = None

        # Use if/elif/else to perform the correct operation.
        if operator == '+':
            result = num1 + num2
        elif operator == '-':
            result = num1 - num2
        elif operator == '*':
            result = num1 * num2
        elif operator == '/':
            # Handle the division by zero error.
            if num2 == 0:
                print("Error: Division by zero is not allowed.")
                return # Exit the function
            result = num1 / num2
        else:
            # Handle cases where the user enters an invalid operator.
            print("Error: Invalid operator. Please use +, -, *, or /.")
            return # Exit the function

        # Check if a valid result was calculated and print the output.
        if result is not None:
            # Print the full equation and the result, formatted to two decimal places.
            print(f"{num1} {operator} {num2} = {result:.2f}")

    except ValueError:
        # Catch potential errors if the user enters non-numeric input.
        print("Error: Invalid input. Please enter valid numbers.")

# Call the main function to start the program.
if __name__ == "__main__":
    main()

