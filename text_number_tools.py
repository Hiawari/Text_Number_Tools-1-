"""Text and number tools.

Asks for a sentence and reports its word count, longest word and reverse,
then asks for a whole number and says whether it is prime.

Run from the terminal:
    python3 text_number_tools.py
"""

import string


def get_words(sentence):
    """Split a sentence into words, dropping punctuation around each word."""
    words = []
    for piece in sentence.split():
        word = piece.strip(string.punctuation)
        if word:
            words.append(word)
    return words


def count_words(sentence):
    """Return how many words the sentence has."""
    return len(get_words(sentence))


def longest_word(sentence):
    """Return the longest word (the first one, if several tie)."""
    words = get_words(sentence)
    if not words:
        return ""
    return max(words, key=len)


def reverse_sentence(sentence):
    """Return the sentence with its characters in reverse order."""
    return sentence[::-1]


def is_prime(number):
    """Return True if the number is prime, otherwise False."""
    if number < 2:
        return False
    if number < 4:
        return True
    if number % 2 == 0:
        return False
    divisor = 3
    while divisor * divisor <= number:
        if number % divisor == 0:
            return False
        divisor += 2
    return True


def read_sentence():
    """Keep asking until the user types a sentence with at least one word."""
    while True:
        sentence = input("Enter a sentence: ").strip()
        if get_words(sentence):
            return sentence
        print("Please type at least one word.")


def read_whole_number():
    """Keep asking until the user types a whole number."""
    while True:
        text = input("Enter a whole number: ").strip()
        try:
            return int(text)
        except ValueError:
            print("That is not a whole number. Try again.")


def print_report(sentence, number):
    """Print the labelled results."""
    prime_text = "Yes" if is_prime(number) else "No"
    print()
    print("=" * 40)
    print("TEXT REPORT")
    print("=" * 40)
    print(f"Sentence      : {sentence}")
    print(f"Word count    : {count_words(sentence)}")
    print(f"Longest word  : {longest_word(sentence)}")
    print(f"Reversed      : {reverse_sentence(sentence)}")
    print()
    print("=" * 40)
    print("NUMBER REPORT")
    print("=" * 40)
    print(f"Number        : {number}")
    print(f"Is it prime?  : {prime_text}")


def main():
    sentence = read_sentence()
    number = read_whole_number()
    print_report(sentence, number)


if __name__ == "__main__":
    main()
