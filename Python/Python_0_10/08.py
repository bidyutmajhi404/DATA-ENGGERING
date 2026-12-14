data = [1, 2, 3, 4, 5, 8]
missing = []
small = min(data)
print(small)
large = max(data)
print(large)
for i in range(small, large + 1):
    if i not in data:
        missing.append(i)
print(missing)
