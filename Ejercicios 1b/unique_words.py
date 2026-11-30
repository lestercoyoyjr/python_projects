text = "this is is a text"

text_unique = list(dict.fromkeys(text.split()))
print("\n", text_unique, " count: ", len(text_unique))

# counted_words = 0
# for words in text_unique:
#     counted_words += 1

# print("\ncounted words: ", counted_words)

def unique_words(text: str) -> int:
    text_unique = list(dict.fromkeys(text.split()))
    # print ("\n text with no duplicates: ", text_unique)
    return len(text_unique)

print(unique_words("this is is a text"))