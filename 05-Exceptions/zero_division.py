# Take two numbers from the user
try:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    # Perform division
    result = num1 / num2

    # Display the result
    print(f"Result: {result}")

# Handle invalid numerical input
except ValueError:
    print("Please enter valid numbers!")

# Handle division by zero
except ZeroDivisionError:
    print("Cannot divide by zero!")