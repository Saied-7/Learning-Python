
def clean_name(name):
    # isspace(): returns True if the string contains only spaces
    if name.isspace():
        return "Empty name found!"

    # strip(): removes extra spaces from both sides
    # title(): capitalizes the first letter of each word
    return name.strip().title()


def main():
    # A list of 5 Marvel characters with messy spacing and letter case
    characters = ["  iron man  ", "THOR", "   black widow", "hulk   ", "   "]

    # Call clean_name() for each item in the list
    for character in characters:
        print(clean_name(character))


if __name__ == "__main__":
    main()