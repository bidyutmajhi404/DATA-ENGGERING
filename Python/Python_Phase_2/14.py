#014. Calculate the average salary of each department

employees = [
    {"id": 1, "name": "Rahul", "department": "IT", "salary": 45000},
    {"id": 2, "name": "Amit", "department": "HR", "salary": 50000},
    {"id": 3, "name": "Priya", "department": "IT", "salary": 60000},
    {"id": 4, "name": "Rohit", "department": "HR", "salary": 40000},
    {"id": 5, "name": "Sneha", "department": "IT", "salary": 75000}
]

HR = []
IT = []

for i in employees:
    if i["department"] == "IT":
        IT.append(i)

    elif i["department"] == "HR":
        HR.append(i)

# IT Average
total = 0

for i in IT:
    total += i["salary"]

result = total / len(IT)
print("IT Average Salary:", result)


# HR Average
total_hr = 0

for i in HR:
    total_hr += i["salary"]

result_hr = total_hr / len(HR)
print("HR Average Salary:", result_hr)