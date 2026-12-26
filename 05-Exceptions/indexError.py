# Store student names in a list
students = ["Saeed", "Rahim", "Karim"]

try:
    # Ask the user to select a student index
    index = int(input("Enter student index: "))

    # Display the selected student's name
    print(f"Student: {students[index]}")

except ValueError:
    print("Please enter a valid number!")

except IndexError:
    print("Student does not exist!")