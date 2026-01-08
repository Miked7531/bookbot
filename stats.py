def count_words(word):
    count = len(word.split())
    return count

def num_of_chars(word):
    char_count_dict = {}
    for char in word:
        lower_char = char.lower()
        if lower_char not in char_count_dict:
            char_count_dict[lower_char] = 1
        else:
            char_count_dict[lower_char] += 1
    return char_count_dict

def sort_on(item):
    return item["num"]

def sort_dict(word):
    # create a list of dictionaries with two key value pairs
    dict_list = []
    for x in word:
        if x.isalpha():
            dict_list.append({"char": x, "num": word[x]})
    dict_list.sort(reverse=True, key=sort_on)
    return dict_list

