# Store student information
student = {
    "name": "Saieed",
    "age": 21,
    "department": "CSE",
    "university": "BGC Trust University"
}

try:
    # Ask which information the user wants
    key = input("What information do you want? ").lower()

    # Display the requested information
    print(student[key])

except KeyError:
    print("Requested information does not exist!")