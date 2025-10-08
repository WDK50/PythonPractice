import csv

# Writing via DictWriter
fieldnames = ["id", "name", "dept", "salary"]
with open("employ.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerow({"id": 1, "name": "Alice",   "dept": "Engineering", "salary": 85000})
    writer.writerow({"id": 2, "name": "Bob",     "dept": "Marketing",   "salary": 62000})

# Reading via DictReader
with open("employ.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        # row is an OrderedDict: {"id": "1", "name": "Alice", ...}
        print(row["name"], "earns", row["salary"], 'from',row['dept'])
