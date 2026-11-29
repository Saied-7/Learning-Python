# Function to display student information
def display_info(student):
    print("Student Information")
    print("==================")

    # Access dictionary values using their keys
    print(f"Name: {student['name']}")
    print(f"Age: {student['age']}")
    print(f"Department: {student['department']}")
    print(f"CGPA: {student['cgpa']}")

    print("==================")
    


# Main function
def main():

    # Create a dictionary using key-value pairs
    student = {
        "name": "Saeed",       # Student name
        "age": 20,             # Student age
        "department": "CSE",    # Student department
        "cgpa": 3.26           # Student CGPA
    }

    # Call the display_info function and pass the dictionary
    display_info(student)


# Call main function to start the program
main()