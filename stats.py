def num_words(book_text):
    words = len(book_text.split())
    return print(f"Found {words} total words")

def num_letter_appearences(book_text):
    analyzed_text = str(book_text.lower())
    letter_dict = {}
    for character in analyzed_text:
        if character not in letter_dict:
            letter_dict[character] = 1 
        else:
            letter_dict[character] += 1
    return letter_dict

def letter_num_dicts(letter_dict):
    characters = []
    for character in letter_dict:
        characters.append[letter_dict[character]]
    return print(characters)



