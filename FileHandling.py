f1=open('testfile.txt','w')
# f1.write('Welcome Back')
# f=f1.read()
f1.write("No Welcome")
f1.close()
# f1.read()
print(f1)
f1=open('testfile.txt')
print(f1.read())

file1 = open('newfile.txt','a')
file1.write('Welcome')

import json

with open("employee.json", "r", encoding="utf-8") as f:
    data = json.load(f)

print(data["employee"])  # Alice

# Open and read the JSON file
# with open('employee.json', 'r') as file:
file= open('employee.json','w')
file=file.write("")
    # data = json.load(file)

# Print the data
print(file)

person_dict = {"name": "Bob",
"languages": ["English", "French"],
"married": True,
"age": 32
}
# parr=[2,4,6,8]
parr = "Welcome to Lahore"
with open('person.json', 'w') as json_file:
  json.dump(person_dict, json_file)
  json.dump(parr, json_file)

import csv

employees = [["Name", "Age", "Job"],
             ["Spongebob", 30, "Cook"],
             ["Patrick", 37, "Unemployed"],
             ["Sandy", 27, "Scientist"]]

file_path = "output.csv"

try:
    with open(file_path, "w", newline="") as file:
        writer = csv.writer(file)
        for row in employees:
            writer.writerow(row)
        print(f"csv file '{file_path}' is created")
except FileExistsError:
    print("That file already exists!")

import csv

with open('person.csv', 'r') as file:
    reader = csv.reader(file)
    # writer = csv.writer()
    for row in reader:
        print(row)