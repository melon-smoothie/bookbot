import sys

if len(sys.argv) < 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)
path_to_file = sys.argv[1]

from stats import count_words, count_characters, charsort

def get_book_text(path_to_file):
    with open(path_to_file) as f:
        file_contents = f.read()
    return file_contents
    
def main():
    wcount = count_words()
    print("============ BOOKBOT ============")
    print(f"Analyzing book fount at {path_to_file}...")
    print("----------- Word Count ----------")
    print(f"Found {wcount} total words")
    print("--------- Character Count -------")
    charlist = charsort()
    for entry in charlist:
        print(f"{entry["char"]}: {entry["num"]}")
    print("============= END ===============")

main()

