sales = [100, 200, 300, 400, 500, 50, 40, 10, 5]

max = sales[0]
min = sales[0]
for i in sales:
    if i > max:
        max = i


for i in sales:
    if i < min:
        min = i

print(f"minimum sales {min}")

print(f"maximum sales {max}")
