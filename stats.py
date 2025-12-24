from operator import itemgetter

def get_book_wordcount(file_path) -> str:
    with open(file_path) as f:
        book_text = f.read()

    word_count = len(book_text.split())
    return f"Found {word_count} total words"

def character_count(file_path) -> dict:
    with open(file_path) as book:
        book_text = book.read()

    char_dict = {}
    for character in book_text:
        lowercase_char = character.lower()
        if lowercase_char in char_dict:
            char_dict[lowercase_char] += 1
        else:
            char_dict[lowercase_char] = 1
    return char_dict

def sort_char_count(char_dict) -> list:
    character_list = []
    for k,v in char_dict.items():
        character_list.append({"char":k, "num":v})

    character_list.sort(key=itemgetter("num"), reverse=True)
    return character_list
