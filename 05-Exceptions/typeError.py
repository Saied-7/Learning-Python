# Define product price and quantity
price = 100
quantity = "5"

try:
    # Calculate the total bill
    total = price * quantity

    print(f"Total bill: {total}")

# Handle incompatible data types
except TypeError:
    print("Invalid data types!")