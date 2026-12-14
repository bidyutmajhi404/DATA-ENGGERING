# 013. Group employees by department using a dictionary, explain this quesstions .
from pprint import pprint
employees = [
    {"id": 1, "name": "Rahul", "department": "IT", "salary": 45000},
    {"id": 2, "name": "Amit", "department": "HR", "salary": 50000},
    {"id": 3, "name": "Priya", "department": "IT", "salary": 75000},
    {"id": 4, "name": "Rohit", "department": "HR", "salary": 35000},
    {"id": 5, "name": "Sneha", "department": "Finance", "salary": 60000},
    {"id": 6, "name": "Raj", "department": "IT", "salary": 55000}
]
result={}
for i in employees:
    department=i["department"]
    if department not in result:
        result[department]=[]
    result[department].append(i)


pprint(result)