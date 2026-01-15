from numpy import inexact


def get_number_of_words(file_contents: str):
    """Accepts a string of words from a book and splits them into a list of words

    Args:
        file_contents: string of text from a book

    Returns:
            the number of words in the book

    """
    split_words = file_contents.split()
    return len(split_words)


def get_character_count(book_text: str) -> dict:
    """Accepts a string of text from a book and returns a dictionary containing the total number of characters

    Args:
        book_text: string of text from a book

    Returns:
            the number of each character in the book

    """
    char_count = {}

    for char in book_text.lower():
        if char not in char_count:
            char_count[char] = 1
        else:
            char_count[char] += 1
    return char_count


def create_dictionary_of_characters(char_count_dict, word_count) -> list:
    """
    Return a list of dictionaries with the format [{"char": n, "total": m}]
    Args:
        char_count_dict: character totals from the books text in a dictionary
        word_count: total number of words present in the book

    Returns:
            list of dictionaries dedicated to each character present and its total count

    """
    char_dictionaries = []
    for key, item in char_count_dict.items():
        char_dictionaries.append({"char": key, "num": item})
    return char_dictionaries


def sort_on(entry):
    return entry["num"]


def sort_dictionary_of_characters(char_dictionaries):
    char_dictionaries.sort(reverse=True, key=sort_on)
    return char_dictionaries
