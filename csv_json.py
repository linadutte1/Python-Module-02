# Module 02: CSV and JSON
import csv
import json

students = [
    {"name": "Asha", "roll_no": 1, "branch": "E&TC"},
    {"name": "Rahul", "roll_no": 2, "branch": "Computer"}
]

# Write and read CSV
with open("students.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "roll_no", "branch"])
    writer.writeheader()
    writer.writerows(students)

with open("students.csv", "r", newline="", encoding="utf-8") as file:
    print("CSV records:")
    for row in csv.DictReader(file):
        print(row)

# Write and read JSON
with open("students.json", "w", encoding="utf-8") as file:
    json.dump(students, file, indent=4)

with open("students.json", "r", encoding="utf-8") as file:
    print("JSON records:")
    print(json.load(file))
