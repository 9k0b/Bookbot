from stats import *

def get_book_text(input_path):
    with open(input_path) as f:
        file_contents = f.read()
    return file_contents

def main():
    book_text = get_book_text("./books/frankenstein.txt")
    character_stats = num_letter_appearences(book_text)
    return book_text, num_words(book_text), print(character_stats), letter_num_dicts(letter_dict)

main()
