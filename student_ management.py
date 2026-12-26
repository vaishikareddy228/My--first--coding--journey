
students = []

def add_student():
    name = input("Enter student name: ")
    roll_no = input("Enter roll number: ")
    marks = float(input("Enter marks out of 500: "))

    student = {
        "name": name,
        "roll_no": roll_no,
        "marks": marks
    }

    students.append(student)
    print("Student added successfully!")

def display_students():
    if not students:
        print("No student records found.")
    else:
        for student in students:
            print("\nName:", student["name"])
            print("Roll Number:", student["roll_no"])
            print("Marks:", student["marks"])

def search_student():
    roll_no = input("Enter roll number: ")

    for student in students:
        if student["roll_no"] == roll_no:
            print("Student found!")
            print("Name:", student["name"])
            print("Marks:", student["marks"])
            return

    print("Student not found!")

def calculate_percentage():
    roll_no = input("Enter roll number: ")

    for student in students:
        if student["roll_no"] == roll_no:
            percentage = (student["marks"] / 500) * 100
            print("Percentage:", percentage, "%")
            return

    print("Student not found!")

def delete_student():
    roll_no = input("Enter roll number to delete: ")

    for student in students:
        if student["roll_no"] == roll_no:
            students.remove(student)
            print("Student deleted successfully!")
            return

    print("Student not found!")

while True:
    print("\n--- STUDENT MANAGEMENT SYSTEM ---")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Calculate Percentage")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        display_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        calculate_percentage()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")
