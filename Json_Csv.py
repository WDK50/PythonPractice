import json

data = {
    "employees": [
        {"id": 1, "name": "Alice",   "dept": "Engineering"},
        {"id": 2, "name": "Bob",     "dept": "Marketing"},
        {"id": 3, "name": "Charlie", "dept": "HR"}
    ]
}

# Write to file with pretty formatting
with open("employees.json", "w") as emp:
    json.dump(data, emp)

#Read csv file data
with open("employees.json", "r") as f:
    data = json.load(f)

print(data)


import csv

rows = [
    ["id", "name",    "dept",       "salary"],
    [1,    "Alice",   "Engineering", 85000],
    [2,    "Bob",     "Marketing",   62000],
    [3,    "Charlie", "HR",          58000],
]

with open("employees.csv", "w") as f:
    writer = csv.writer(f)
    writer.writerows(rows)

with open("employees.csv", "r",newline='') as f:
    reader = csv.reader(f)
    # header = next(reader)       # ["id", "name", "dept", "salary"]
    for row in reader:
        print(row)
