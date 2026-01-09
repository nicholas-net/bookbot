from stats import get_number_of_words, get_character_count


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
    book_path = "/home/nicholas/workspace/github.com/nicholas-net/bookbot/books/frankenstein.txt"
    book_text = get_book_text(book_path)
    word_count = get_number_of_words(book_text)
    char_count = get_character_count(book_text)
    print(f"Found {word_count} total words")
    print(char_count)

if __name__ == "__main__":
    main()


