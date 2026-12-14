sales = [100, 200, 300, 400, 500, 50, 40, 10, 5]

max = sales[0]
min = sales[0]
for i in sales:
    if i > max:  # noqa: PLR1730
        max = i


for i in sales:
    if i < min:  # noqa: PLR1730
        min = i

print(f"minimum sales {min}")

print(f"maximum sales {max}")
