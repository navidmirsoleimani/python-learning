
def read_content(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()


def tokenize_words(content):
    """Normalize text and return a list of valid words."""
    words = [
        word.lower().strip(".,!?;:")
        for word in content.split()
    ]

    return [word for word in words if word]


def count_words(content):
    return len(tokenize_words(content))


def count_sentences(content):
    """Count sentence-ending punctuation marks."""
    return sum(content.count(char) for char in ".?!")


def get_word_frequencies(content):
    frequencies = {}

    for word in tokenize_words(content):
        frequencies[word] = frequencies.get(word, 0) + 1

    return frequencies


def sort_word_frequencies(frequencies):
    """Sort by frequency descending, then alphabetically."""
    return sorted(
        frequencies.items(),
        key=lambda item: (-item[1], item[0])
    )


def count_unique_words(frequencies):
    return len(frequencies)


def calculate_average_word_length(content):
    words = tokenize_words(content)

    if not words:
        return 0

    return sum(len(word) for word in words) / len(words)


def display_report(content):
    frequencies = get_word_frequencies(content)
    sorted_frequencies = sort_word_frequencies(frequencies)

    print("\n" + "=" * 40)
    print("              TEXT ANALYZER")
    print("=" * 40)

    print("\nOriginal text:")
    print("-" * 40)
    print(content if content.strip() else "No content available.")

    print("\nText statistics:")
    print("-" * 40)
    print(f"Total words: {count_words(content)}")
    print(f"Total characters: {len(content)}")
    print(f"Total sentences: {count_sentences(content)}")
    print(f"Unique words: {count_unique_words(frequencies)}")
    print(f"Average word length: {calculate_average_word_length(content):.2f}")

    print("\nMost frequent words:")
    print("-" * 40)

    if not sorted_frequencies:
        print("No words found.")
    else:
        for index, (word, frequency) in enumerate(
            sorted_frequencies[:5],
            start=1
        ):
            print(f"{index}. {word}: {frequency}")

    print("\n" + "=" * 40)


def main():
    file_path = "sample.txt"

    try:
        content = read_content(file_path)
    except FileNotFoundError:
        print(f"Error: The file '{file_path}' was not found.")
        return
    except UnicodeDecodeError:
        print(f"Error: Could not decode '{file_path}'. Check its encoding.")
        return

    display_report(content)


if __name__ == "__main__":
    main()
