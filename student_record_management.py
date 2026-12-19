# Module 02: Student Record Management System
# CRUD = Create, Read, Update, Delete
import json
from pathlib import Path

FILE_NAME = Path("student_records.json")

def load_records():
    if FILE_NAME.exists():
        try:
            with FILE_NAME.open("r", encoding="utf-8") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            print("Could not read the data file. Starting with an empty list.")
    return []

def save_records(records):
    with FILE_NAME.open("w", encoding="utf-8") as file:
        json.dump(records, file, indent=4)

def add_student(records):
    roll_no = input("Enter roll number: ").strip()
    if any(student["roll_no"] == roll_no for student in records):
        print("That roll number already exists.")
        return
    name = input("Enter student name: ").strip()
    branch = input("Enter branch: ").strip()
    records.append({"roll_no": roll_no, "name": name, "branch": branch})
    save_records(records)
    print("Student added successfully.")

def view_students(records):
    if not records:
        print("No student records found.")
        return
    for student in records:
        print(f'Roll No: {student["roll_no"]} | Name: {student["name"]} | Branch: {student["branch"]}')

def update_student(records):
    roll_no = input("Enter roll number to update: ").strip()
    for student in records:
        if student["roll_no"] == roll_no:
            student["name"] = input("Enter new name: ").strip()
            student["branch"] = input("Enter new branch: ").strip()
            save_records(records)
            print("Student updated successfully.")
            return
    print("Student not found.")

def delete_student(records):
    roll_no = input("Enter roll number to delete: ").strip()
    for index, student in enumerate(records):
        if student["roll_no"] == roll_no:
            records.pop(index)
            save_records(records)
            print("Student deleted successfully.")
            return
    print("Student not found.")

def main():
    records = load_records()
    while True:
        print("\\n--- Student Record Management ---")
        print("1. Add student (Create)")
        print("2. View students (Read)")
        print("3. Update student (Update)")
        print("4. Delete student (Delete)")
        print("5. Exit")
        choice = input("Choose an option: ").strip()

        try:
            if choice == "1":
                add_student(records)
            elif choice == "2":
                view_students(records)
            elif choice == "3":
                update_student(records)
            elif choice == "4":
                delete_student(records)
            elif choice == "5":
                print("Goodbye!")
                break
            else:
                print("Please choose a number from 1 to 5.")
        except OSError as error:
            print("File error:", error)

if __name__ == "__main__":
    main()
