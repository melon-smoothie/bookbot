import sys

path_to_file = sys.argv[1]

def get_book_text(path_to_file):
    with open(path_to_file) as f:
        file_contents = f.read()
    return file_contents

def count_words():
    num_words = 0
    book_text = get_book_text(path_to_file)
    words = book_text.split()
    for word in words:
        num_words += 1
    return num_words

def count_characters():
    count_words()
    num_characters = {}
    book_text = get_book_text(path_to_file)
    characters = book_text.lower()
    for character in characters:
        num_characters[character] = num_characters.get(character, 0) + 1
    return num_characters

def sort_on(items):
    return items["num"]

def charsort():
    dict = count_characters()
    charlist = []
    for char, num in dict.items():
        newdict = {}
        if char.isalpha() == True:
            newdict["char"] = char
            newdict["num"] = num
            charlist.append(newdict)
    charlist.sort(reverse=True, key=sort_on)
    return charlist
