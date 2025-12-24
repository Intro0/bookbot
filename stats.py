from collections import Counter

def get_num_words(text):
    return len(text.split())

def get_num_characters(text):
    chars = [char.lower() for char in text if char.isalpha()]
    return dict(Counter(chars))


def sort_on(d):
    return d["num"]


def sort_characters(char_dict):
    char_list = [{"char": char, "num": count} for char, count in char_dict.items()]
    char_list.sort(key=sort_on, reverse=True)
    return char_list
