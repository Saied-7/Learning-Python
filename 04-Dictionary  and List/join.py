def join_words(words, separator):
    # join(): combines all list items into one string
    return separator.join(words)


def main():
    words = ["i", "love", "python", "programming"]

    sentence = join_words(words, " ")
    # capitalize(): makes the first letter of the string uppercase
    print(sentence.capitalize())

    print(join_words(words, "_"))

    print(join_words(words, "-"))


if __name__ == "__main__":
    main()