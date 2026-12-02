def get_words(filename):
    with open(filename, "r", encoding="utf-8") as file:
        text = file.read()
    return text.split()


def save_counts(counts, output_file="word_counts.txt"):
    with open(output_file, "w", encoding="utf-8") as file:
        for word, count in counts.items():
            file.write(f"{word}: {count}\n")


def main():
    counts = {}
    words = get_words("Bangladesh.txt")
    lowercase_words = [word.lower() for word in words]

    for word in lowercase_words:
        counts[word] = counts.get(word, 0) + 1

    save_counts(counts)



main()