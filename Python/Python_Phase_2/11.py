#011. Create a list of dictionaries containing 10 employee records with ID, name, department, and salary.
emp1={
    "id":1,
    "name":"Bidyut",
    "department":"IT",
    "salary":60000
    }
emp2={
    "id":2,
    "name":"Sanju",
    "department":"HR",
    "salary":50000
}
emp3={
    "id":3,
    "name":"Ram",
    "department":"IT",
    "salary":80000
    }
emp4={
    "id":4,
    "name":"Rajesh",
    "department":"server",
    "salary":90000
}
data=[emp1,emp2,emp3,emp4]
for i in data:
    print(i["name"])
