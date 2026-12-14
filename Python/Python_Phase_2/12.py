# 012. Filter employees belonging to the IT department.
employees = [
    {"id": 1, "name": "Rahul", "department": "IT", "salary": 45000},
    {"id": 2, "name": "Amit", "department": "HR", "salary": 60000},
    {"id": 3, "name": "Priya", "department": "IT", "salary": 75000},
    {"id": 4, "name": "Rohit", "department": "Finance", "salary": 35000},
    {"id": 5, "name": "Sneha", "department": "IT", "salary": 55000}
]
IT_LIST=[]
for i in employees: 
    if i["department"]=="IT":
        IT_LIST.append(i)

for i in IT_LIST:
    print(i)
