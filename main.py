from stats import get_number_of_words, get_character_count, create_dictionary_of_characters, \
    sort_dictionary_of_characters

import sys


def get_book_text(file_path: str):
    """
    Function accepts a filepath and prints books contents as a string

    Args:
        file_path: location for the books .txt file to be converted and printed

    Returns:
        None
    """
    with open(file_path) as f:
        file_contents = f.read()
    return file_contents

def main():

    book_path = sys.argv[1]
    print(book_path)
    print("Usage: python3 main.py <path_to_book>")

    book_text = get_book_text(book_path)
    word_count = get_number_of_words(book_text)
    char_count = get_character_count(book_text)
    char_dicts = create_dictionary_of_characters(char_count, word_count)
    sorted_char_dict = sort_dictionary_of_characters(char_dicts)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}")
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")
    print("--------- Character Count -------")
    for i in range(len(sorted_char_dict)):
        char = sorted_char_dict[i]["char"]
        count = sorted_char_dict[i]["num"]
        if char.isalpha():
            print(f"{char}: {count}")

    sys.exit(1)

if __name__ == "__main__":
    main()


