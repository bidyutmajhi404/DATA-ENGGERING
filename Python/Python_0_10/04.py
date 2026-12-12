sentence = "python is easy and python is fun"

words = sentence.split()  # split the sentence in word and store in list
print(type(words))
print(words)

word_count = {}

for word in words:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1

for word, count in word_count.items():
    print(f"{word}: {count}")
