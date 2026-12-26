
# Ask the user to enter a number
try:
    number = int(input("Enter a number: "))

    # Display the converted integer
    print(f"Your number is: {number}")

# Handle invalid integer input
except ValueError:
    print("Invalid input!")