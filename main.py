import sys
from stats import count_words, num_of_chars, sort_dict

def get_book_path():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    return sys.argv[1]

def get_book_text(filepath):
    file_contents = filepath.read()
    return file_contents

def main():
    #book_chosen = int(input("Choose a book, 1 for frankenstein, 2 for mobydick, 3 for prideandprejudice."))
    path = get_book_path()
    with open(path) as f:
        book = get_book_text(f)
        num_words = count_words(book)
        char_count = num_of_chars(book)
        sorted_dict = sort_dict(char_count)
        print("============ BOOKBOT ============")
        print(f"Analyzing book found at {path}...")
        print("----------- Word Count ----------")
        print(f"Found {num_words} total words")
        print("--------- Character Count -------")
        for item in sorted_dict:
            print(f"{item['char']}: {item['num']}")
        print("============= END ===============")
        
main()