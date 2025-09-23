def count_words(book_text):
    num_words = book_text.split()
    return len(num_words)

def count_characters(book_text):
    character_dict = {}
    lowercase_text = book_text.lower()
    for character in lowercase_text:
        if character in character_dict:
            character_dict[character] += 1
        else:
            character_dict[character] = 1
    return character_dict

def sort_on(items):
    return items["num"]

def sort_characters(counts):
    sorted_list = []
    for ch in counts:
        if ch.isalpha():
            sorted_list.append({"char": ch, "num": counts[ch]})
    sorted_list.sort(reverse=True, key=sort_on)
    return sorted_list