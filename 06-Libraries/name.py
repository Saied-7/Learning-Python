import sys

# Check whether an argument was provided
if len(sys.argv) == 2:

    # Get the name from command line
    name = sys.argv[1]

    # Print greeting message
    print(f"Hello, {name}!")

else:
    print("Usage: python hello.py name")