# Create a dictionary
student = {
    "name": "MOHAMMAD SAIDUL HOQUE",
    "age": 21,
    "cgpa": 3.26,
    "department": "CSE"
}

# Update dictionary values
student.update({"age": 22, "cgpa": 3.76})


# Function to display dictionary information
def display_info(student):

    # Loop through both keys and values using items()
    for key, value in student.items():

        # Print each key and its corresponding value
        print(f"{key}: {value}")


# Main function
def main():
    display_info(student)


# Call main function
main()