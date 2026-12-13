
import csv
import os

FILE = "students.csv"

def load_students():
    students = {}

    if os.path.exists(FILE):
        with open(FILE, "r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)

            for row in reader:
                students[row["roll"]] = {
                    "name": row["name"],
                    "marks": row["marks"]
                }

    return students

def save_students():
    with open(FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["roll", "name", "marks"])

        for roll, details in students.items():
            writer.writerow([
                roll,
                details["name"],
                details["marks"]
            ])

def add_student():
    roll = input("Enter roll number: ")

    if roll in students:
        print("Roll number already exists")
        return

    name = input("Enter student name: ")
    marks = input("Enter marks: ")

    try:
        mark = float(marks)
        if not 0 <= mark <= 100:
            print("Marks must be between 0 and 100")
            return
    except ValueError:
        print("Invalid marks")
        return

    students[roll] = {"name": name, "marks": marks}
    save_students()
    print("Student added successfully")

def search_student():
    roll = input("Enter roll number: ")

    if roll in students:
        print("Name:", students[roll]["name"])
        print("Marks:", students[roll]["marks"])
    else:
        print("Student not found")

def delete_student():
    roll = input("Enter roll number: ")

    if roll in students:
        del students[roll]
        save_students()
        print("Student deleted successfully")
    else:
        print("Student not found")

def display_students():
    if not students:
        print("No student records found")
        return

    for roll, details in students.items():
        print(
            "Roll:", roll,
            "| Name:", details["name"],
            "| Marks:", details["marks"]
        )

students = load_students()

while True:
    print("\n--- STUDENT MANAGEMENT SYSTEM ---")
    print("1. Add Student")
    print("2. Search Student")
    print("3. Delete Student")
    print("4. Display Students")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        search_student()
    elif choice == "3":
        delete_student()
    elif choice == "4":
        display_students()
    elif choice == "5":
        print("Exiting system")
        break
    else:
        print("Invalid choice")