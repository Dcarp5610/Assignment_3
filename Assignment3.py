import os

# Student Class
class Student:
    def __init__(self, student_id, first_name, last_name, gpa, semester):
        self.student_id = student_id
        self.first_name = first_name
        self.last_name = last_name
        self.gpa = gpa
        self.semester = semester

    def __str__(self):
        return f"{self.student_id}\t{self.first_name}\t{self.last_name}\t{self.gpa:.1f}\t{self.semester}"

# Load existing data
def load_students(filename="data.txt"):
    students = []
    if os.path.exists(filename):
        with open(filename, "r") as f:
            for line in f:
                parts = line.strip().split(",")
                if len(parts) == 5:
                    sid, fn, ln, gpa, sem = parts
                    students.append(Student(int(sid), fn, ln, float(gpa), int(sem)))
    return students

# Save data
def save_students(students, filename="data.txt"):
    with open(filename, "w") as f:
        for s in students:
            f.write(f"{s.student_id},{s.first_name},{s.last_name},{s.gpa},{s.semester}\n")
    print("Data saved to local file successfully!")

# Add student
def add_student(students):
    print("Enter id of the student, followed by the student's information.")
    while True:
        sid = int(input("Id: "))
        fn = input("First name: ").strip()
        ln = input("Last name: ").strip()
        gpa = float(input("GPA: "))
        sem = int(input("Semester: "))

        # Duplicate ID check
        if any(s.student_id == sid for s in students):
            print("Incorrect Id. Id already exist in the system.")
        # Duplicate student check
        elif any(s.first_name == fn and s.last_name == ln and s.semester == sem for s in students):
            print("The student already enrolled. No action is required..")
        else:
            new_student = Student(sid, fn, ln, gpa, sem)
            students.append(new_student)
            print("Student Enrolled in the system")
            print(new_student)

        again = input("Do you want to add more students? y(yes)/n(no) ").strip().lower()
        if again not in ("y", "yes"):
            break

# Search student
def search_student(students):
    while True:
        print("To search using the Id enter 1. To search using the first name and last name enter 2. Enter -1 to return to the previous menu")
        choice = input().strip()
        if choice == "-1":
            return
        elif choice == "1":
            sid = int(input("Please Enter the id of the student: "))
            for s in students:
                if s.student_id == sid:
                    print("Student found ", s)
                    break
            else:
                print("Student not found")
        elif choice == "2":
            fn = input("Please Enter the first name of the student: ").strip()
            ln = input("Please Enter the last name of the student: ").strip()
            for s in students:
                if s.first_name == fn and s.last_name == ln:
                    print("Student found ", s)
                    break
            else:
                print("Student not found")

# Edit student
def edit_student(students):
    while True:
        sid = int(input("Enter the id of the student. Enter -1 to return to the previous menu "))
        if sid == -1:
            return
        for s in students:
            if s.student_id == sid:
                s.first_name = input("First name: ").strip()
                s.last_name = input("Last name: ").strip()
                s.gpa = float(input("GPA: "))
                s.semester = int(input("Semester: "))
                print("Student's new info is ", s)
                break
        else:
            print("Student not found")

# Remove student
def remove_student(students):
    while True:
        print("Enter id of the student that you want to remove from the students' registry.")
        sid = int(input("id: "))
        for s in students:
            if s.student_id == sid:
                students.remove(s)
                print("Student removed")
                break
        else:
            print("Student not found")

        again = input("Do you want to remove more students? y(yes)/n(no) ").strip().lower()
        if again not in ("y", "yes"):
            break

# Print student list
def print_students(students):
    for s in students:
        print(s)

# Menu
def show_menu():
    print("What would you like to do today?")
    print("-Add a student? enter 1")
    print("-Search for student 2")
    print("-Edit student info? enter 3")
    print("-Remove a student? enter 4")
    print("-Print the student list? enter 5")
    print("-Save the data to a file? enter 6")
    return input().strip()

# Main
def main():
    students = load_students()
    print("Welcome to the Students Enrollment system")

    while True:
        choice = show_menu()
        if choice == "1":
            add_student(students)
        elif choice == "2":
            search_student(students)
        elif choice == "3":
            edit_student(students)
        elif choice == "4":
            remove_student(students)
        elif choice == "5":
            print_students(students)
        elif choice == "6":
            save_students(students)
        else:
            print("Invalid option")

        cont = input("What you like to continue(y/yes), or exit the program(n/no)? ").strip().lower()
        if cont not in ("y", "yes"):
            save_students(students)  # auto-save on exit
            print("Goodbye!")
            break

if __name__ == "__main__":
    main()