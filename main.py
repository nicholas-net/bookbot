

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

def get_number_of_words(file_contents:str):
    split_words = file_contents.split()
    return split_words


def main():
    book_path = "/home/nicholas/workspace/github.com/nicholas-net/bookbot/books/frankenstein.txt"
    book_text = get_book_text(book_path)
    word_count = get_number_of_words(book_text)
    print(f"Found {len(word_count)} total words")

if __name__ == "__main__":
    main()


