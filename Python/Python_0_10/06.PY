data = [101, 102, 103, 104, 105, 106, 101, 102, 102, 101, 103]
uniq = []

for i in data:
    if i not in uniq:
        uniq.append(i)
print(uniq)
