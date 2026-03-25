import re
from collections import Counter


# Substring Match - Specific Word Count
# The count_specific_word function takes in a string to search and a search word,
# returning the correct count of the search word in the string.
def count_specific_word(text, search_word):
    if not text or not search_word:
        return 0

    text = text.lower()
    search_word = search_word.lower()

    count = 0
    words = text.split()

    # For loop is used in the script
    for word in words:
        clean_word = word.strip(".,!?;:\"'()")

        # If/else conditional is used in the script
        if clean_word == search_word:
            count += 1

    return count


# Regex Match - Identify Most Common Word
# The identify_most_common_word function takes in a string and correctly returns the most common word.
def identify_most_common_word(text):
    if not text.strip():
        return None

    # Regex is used to extract words
    words = re.findall(r'\b\w+\b', text.lower())

    if not words:
        return None

    word_counts = Counter(words)
    return word_counts.most_common(1)[0][0]


# Substring Match - Calculate Average Word Count
# The calculate_average_word_length function takes in a string and correctly returns
# the average word length in the string as a float.
def calculate_average_word_length(text):
    if not text.strip():
        return 0.0

    words = text.split()
    total_length = 0
    count = 0

    # For loop is used in the script
    for word in words:
        clean_word = word.strip(".,!?;:\"'()")

        # If/else conditional is used in the script
        if clean_word:
            total_length += len(clean_word)
            count += 1

    if count == 0:
        return 0.0

    return total_length / count


# Substring Match - Count Paragraphs
# The count_paragraphs function takes in a string and correctly returns the number of paragraphs as an integer.
def count_paragraphs(text):
    if not text.strip():
        return 1

    paragraphs = text.split("\n\n")
    return len(paragraphs)


# Substring Match - Count Sentences
# The count_sentences function takes in a string and correctly returns the number of sentences as an integer.
def count_sentences(text):
    if not text.strip():
        return 1

    count = 0

    # For loop is used in the script
    for char in text:
        # If/else conditional is used in the script
        if char in ".!?":
            count += 1

    return count


def main():
    print("=== News Article Text Analysis ===\n")

    # While loop is used in the script
    while True:
        choice = input("Enter '1' to load file or '2' to paste text: ")

        # If/else conditional is used in the script
        if choice == "1":
            try:
                file = open("article.txt", "r", encoding="utf-8")
                text = file.read()
                file.close()
                print("File loaded successfully!\n")
                break
            except:
                print("File not found. Try again.\n")

        elif choice == "2":
            text = input("Paste your article:\n")
            break

        else:
            print("Invalid input. Try again.\n")

    search_word = input("\nEnter word to search: ")

    print("\n=== Results ===")
    print("Specific Word Count:", count_specific_word(text, search_word))
    print("Most Common Word:", identify_most_common_word(text))
    print("Average Word Length:", round(calculate_average_word_length(text), 2))
    print("Paragraph Count:", count_paragraphs(text))
    print("Sentence Count:", count_sentences(text))


if __name__ == "__main__":
    main()