# Cuya, Julianne Margarette G.
# BSIT 2108

# Advanced Data Handling in Python: Student Records Management (OOP with Hints)

class Student:
    def __init__(self, id, name, email, grades=None, courses=None):
        self.id = id
        self.name = name
        self.email = email
        self.grades = grades if grades is not None else {}
        self.courses = courses if courses is not None else set()
        
    def __str__(self):
        return f"ID: {self.id}\nName: {self.name}\nEmail: {self.email}\nGrades: {self.grades}\nCourses: {self.courses}"
    
class StudentRecords:
    def __init__(self):
        self.student_list = []
        
    def add_student(self, id, name, email, grades=None, courses=None):
        new_student = Student(id, name, email, grades, courses)
        self.student_list.append(new_student)
        
    def update_student(self, id, name, email, grades=None, courses=None):
        for student in self.student_list:
            if student.id == id:
                student.name = name
                student.email = email
                student.grades = grades
                student.courses = courses
                return
            
    def delete_student(self, id):
        self.student_list = [student for student in self.student_list if student.id != id]
            
    def enroll_course(self, id, course):
        for student in self.student_list:
            if student.id == id:
                student.courses.add(course)
                return

    def search_student(self, id):
        for student in self.student_list:
            if student.id == id:
                return student
        return None

student_records = StudentRecords()

while True:
    try:
        print("===== Student Records Management System =====")
        print()
        print("1. Add Student")
        print("2. Update Student Information")
        print("3. Delete Student")
        print("4. Enroll Course")
        print("5. Search Student by ID")
        print("6. Exit")

        user_choice = int(input("Enter your choice: "))

        if user_choice == 1:
            id = int(input("Enter Student ID: "))
            name = input("Enter Student Name: ")
            email = input("Enter Student Email: ")
            grades_input = input("Enter Grades (e.g., Math:90,Science:85) or leave blank: ")
            courses_input = input("Enter Courses (e.g., Math,Science) or leave blank: ")
            grades = {k.strip(): int(v.strip()) for k, v in (grade.split(':') for grade in grades_input.split(','))} if grades_input else {}
            courses = set(course.strip() for course in courses_input.split(',')) if courses_input else set()
            student_records.add_student(id, name, email, grades, courses)
            print("Student added successfully.")
            print()

        elif user_choice == 2:
            id = int(input("Enter Student ID to update: "))
            name = input("Enter new Student Name: ")
            email = input("Enter new Student Email: ")
            grades_input = input("Enter new Grades (e.g., Math:90,Science:85) or leave blank: ")
            courses_input = input("Enter new Courses (e.g., Math,Science) or leave blank: ")
            grades = {k.strip(): int(v.strip()) for k, v in (grade.split(':') for grade in grades_input.split(','))} if grades_input else {}
            courses = set(course.strip() for course in courses_input.split(',')) if courses_input else set()
            student_records.update_student(id, name, email, grades, courses)
            print("Student updated successfully.")
            print()

        elif user_choice == 3:
            id = int(input("Enter Student ID to delete: "))
            student_records.delete_student(id)
            print("Student deleted successfully.")

        elif user_choice == 4:
            id = int(input("Enter Student ID to enroll in a course: "))
            course = input("Enter Course Name: ")
            student_records.enroll_course(id, course)
            print("Course enrolled successfully.")
            print()

        elif user_choice == 5:
            id = int(input("Enter Student ID to find: "))
            student = student_records.search_student(id)
            if student:
                print("Student found:")
                print(student)
            else:
                print("Student not found.")
            print()

        elif user_choice == 6:
            print("System terminated.")
            break
            
        else:
            print("Invalid choice. Please try again.")
            print()
        
    except Exception as e:
        print(f"An error occurred: {e}")
        continue