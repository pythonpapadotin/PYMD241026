import csv

students = [
    {'name': 'dele', 'marks': 100},
    {'name': 'shyam', 'marks': 99},
    {'name': 'pillai', 'marks': 99},
    {'name': 'romeo', 'marks': 97},
    {'name': 'sandeep', 'marks': 96}
]

with open("students.csv", "w") as fp:
    writer = csv.DictWriter(fp, fieldnames=['name', 'marks'])
    writer.writeheader()
    writer.writerows(students)

with open("students.csv", "r") as fp:
    reader = csv.DictReader(fp)
    for dict_row in reader:
        print(dict_row, type(dict_row))
