numbers = [10, 20, 15, 13, 14, 17, 18, 8]
odd = []
even = []

for i in numbers:
    if i % 2 == 0:
        even.append(i)
    else:
        odd.append(i)
print(odd)
print(even)
