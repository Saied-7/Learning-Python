# Dictionary containing words and their corresponding points
word = {
    "PAIR": 4,
    "HAIR": 4,
    "CHAIR": 5,
    "GRAPHIC": 7
}

def main():
    print("Welcome to spelling bee!")
    print("Your letters are: A I P C R H G")

    # Continue the game while the dictionary is not empty
    while len(word) > 0:
        # Display how many words are left to guess
        print(f"{len(word)} words left")

        # Take a word from the user
        guess = input("Guess a word: ")

        # If the user guesses GRAPHIC, they win the game
        if guess == "GRAPHIC":
            word.clear()  # Remove all items from the dictionary
            print("You're won!")

        # Check whether the guessed word exists as a dictionary key
        if guess in word.keys():

            # Remove the guessed word and return its corresponding points
            point = word.pop(guess)

            # Display the points earned
            print(f"Good job! you scored {point} point.")

# Call the main function
main()