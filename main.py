import sys
from stats import *

def main ():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    else:
        book_path = sys.argv[1]
        text = get_book_text(book_path)
        num_words = count_words(text)
        num_characters = count_characters(text)
        sorted_characters = sort_characters(num_characters)
        print_report(book_path, num_words, sorted_characters)

def print_report(book_path, num_words, sorted_characters):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for entry in sorted_characters:
        print(f"{entry['char']}: {entry['num']}")
    print("============= END ===============")

def get_book_text(filepath):
    with open(filepath) as f:
        return f.read()

main()