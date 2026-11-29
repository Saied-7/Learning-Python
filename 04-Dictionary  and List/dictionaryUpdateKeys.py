# Create a dictionary
student = {
    "name": "Saeed",
    "age": 20,
    "department": "CSE",
    "cgpa": 3.26
}

# Update dictionary values
student.update({"age": 21, "cgpa": 3.50})


# Function to display dictionary information
def display_info(student):

    # Loop through all the keys of the dictionary
    for key in student.keys():

        # Print each key and its corresponding value
        print(f"{key}: {student[key]}")


# Main function
def main():
    display_info(student)


# Call main function
main()