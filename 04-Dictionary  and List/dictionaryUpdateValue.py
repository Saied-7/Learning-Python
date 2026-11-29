# Create a dictionary
student = {
    "name": "MOHAMMAD SAIDUL HOQUE",
    "age": 21,
    "cgpa": 3.26
}

# Update dictionary values
student.update({"age": 22, "cgpa": 3.76})

# Function to display dictionary values
def display_info(student):

    # Loop through all values of the dictionary
    for value in student.values():
        print(value)

# Main function
def main():
    display_info(student)

# Call main function
main()