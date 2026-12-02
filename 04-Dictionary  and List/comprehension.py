# Function to read words from a text file
def get_words(filename):

    # Open the file in read mode with UTF-8 encoding
    with open(filename, "r", encoding="utf-8") as file:

        # Read the entire content of the file
        text = file.read()

    # Split the text into a list of words and return it
    return text.split()


# Function to save word counts into an output file
def save_counts(counts, output_file="word_counts.txt"):

    # Open the output file in write mode
    with open(output_file, "w", encoding="utf-8") as file:

        # Loop through each word and its count in the dictionary
        for word, count in counts.items():

            # Write each word and its count into the file
            file.write(f"{word}: {count}\n")


# Main function
def main():

    # Create an empty dictionary to store word frequencies
    counts = {}

    # Get all words from Bangladesh.txt file
    words = get_words("Bangladesh.txt")

    # Convert every word into lowercase using list comprehension
    lowercase_words = [word.lower() for word in words]

    # Loop through each lowercase word
    for word in lowercase_words:

        # Count word frequency using dictionary
        # If the word exists, increase its count by 1
        # Otherwise, start counting from 0 and add 1
        counts[word] = counts.get(word, 0) + 1

    # Save all word counts into word_counts.txt
    save_counts(counts)


# Call the main function to execute the program
main()