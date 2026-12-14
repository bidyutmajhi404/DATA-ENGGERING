#010. Create a function that accepts employee records and returns employees earning more than ■50,000.
employees = [
    {"id": 1, "name": "Rahul", "salary": 45000},
    {"id": 2, "name": "Amit", "salary": 60000},
    {"id": 3, "name": "Priya", "salary": 75000},
    {"id": 4, "name": "Rohit", "salary": 35000},
    {"id": 5, "name": "Sneha", "salary": 90000},
]


def calculate(employees):
    update_list = []
    for i in employees:
        # print(i)
        if i["salary"] > 50000:
            update_list.append(i)
    return update_list


result = calculate(employees)
for i in result:
    print(i)
