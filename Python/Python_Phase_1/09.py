# 009. Create a function that accepts transaction amounts and returns total revenue.
data = [10, 20, 30, 40, 50, 60, 70]


def total_renue(data):
    total = 0
    for i in data:
        total += i
    return total


print(total_renue(data))
