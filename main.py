from pathlib import Path
from stats import get_book_wordcount, character_count, sort_char_count
import sys

def display_help():
    print("Usage: python3 main.py <path_to_book>")

def get_book_text(file_path) -> str:
    with open(file_path) as f:
        return f.read()

def main():
    # Check for an incorrect number of command line arguments
    if len(sys.argv) != 2:
        display_help()
        sys.exit(1)
    
    # book_path = Path("books") / "frankenstein.txt"
    book_path = sys.argv[1]

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(get_book_wordcount(book_path))
    print("--------- Character Count -------")
    char_count_dict = sort_char_count(character_count(book_path))
    for x in char_count_dict:
        if x["char"].isalpha():
            print(f"{x["char"]}: {x["num"]}")
    print("============= END ===============")


main()
