sentence = "python is easy and python is fun and python "

# split the sentence in word and store in list
words = sentence.split()
print(type(words))
print(words)

# dict to store the count
word_count = {}

for word in words:
    if word in word_count:
        word_count[word] += 1
        print(f"if blok{word_count}")
    else:
        word_count[word] = 1
        print(f"else blok{word_count}")

for word, count in word_count.items():
    print(f"{word}: {count}")
print(word_count)
