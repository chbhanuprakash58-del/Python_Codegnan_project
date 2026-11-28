class Person:
    def __init__(self, person_id, name):
        self.person_id = person_id
        self.name = name

    def display(self):
        print("ID:", self.person_id)
        print("Name:", self.name)


class Student(Person):
    def __init__(self, student_id, name, age, course):
        super().__init__(student_id, name)
        self.age = age
        self.course = course

    def display(self):
        super().display()
        print("Age:", self.age)
        print("Course:", self.course)


class Faculty(Person):
    def __init__(self, faculty_id, name, subject):
        super().__init__(faculty_id, name)
        self.subject = subject

    def display(self):
        super().display()
        print("Subject:", self.subject)


class College:
    def __init__(self):
        self.students = []
        self.faculties = []

    def find_person(self, records, person_id):
        for person in records:
            if person.person_id == person_id:
                return person
        return None

    def add_student(self):
        student_id = int(input("Enter Student ID: "))

        if self.find_person(self.students, student_id) is not None:
            print("Student already exists!")
            return

        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        course = input("Enter Course: ")

        student = Student(student_id, name, age, course)
        self.students.append(student)
        print("Student added successfully!")

    def add_faculty(self):
        faculty_id = int(input("Enter Faculty ID: "))

        if self.find_person(self.faculties, faculty_id) is not None:
            print("Faculty already exists!")
            return

        name = input("Enter Name: ")
        subject = input("Enter Subject: ")

        faculty = Faculty(faculty_id, name, subject)
        self.faculties.append(faculty)
        print("Faculty added successfully!")

    def display_records(self, records):
        if not records:
            print("No records found!")
            return

        for person in records:
            print("----------------")
            person.display()

    def search_person(self, records):
        person_id = int(input("Enter ID: "))
        person = self.find_person(records, person_id)

        if person is None:
            print("Record not found!")
            return

        person.display()

    def delete_person(self, records):
        person_id = int(input("Enter ID: "))
        person = self.find_person(records, person_id)

        if person is None:
            print("Record not found!")
            return

        records.remove(person)
        print("Record deleted successfully!")

    def update_student(self):
        student_id = int(input("Enter Student ID: "))
        student = self.find_person(self.students, student_id)

        if student is None:
            print("Student not found!")
            return

        student.name = input("Enter New Name: ")
        student.age = int(input("Enter New Age: "))
        student.course = input("Enter New Course: ")

        print("Student updated successfully!")

    def update_faculty(self):
        faculty_id = int(input("Enter Faculty ID: "))
        faculty = self.find_person(self.faculties, faculty_id)

        if faculty is None:
            print("Faculty not found!")
            return

        faculty.name = input("Enter New Name: ")
        faculty.subject = input("Enter New Subject: ")

        print("Faculty updated successfully!")

    def menu(self):
        while True:
            print("\n===== COLLEGE MANAGEMENT SYSTEM =====")
            print("1. Add Student")
            print("2. Display Students")
            print("3. Search Student")
            print("4. Update Student")
            print("5. Delete Student")
            print("6. Add Faculty")
            print("7. Display Faculty")
            print("8. Search Faculty")
            print("9. Update Faculty")
            print("10. Delete Faculty")
            print("11. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.add_student()
            elif choice == "2":
                self.display_records(self.students)
            elif choice == "3":
                self.search_person(self.students)
            elif choice == "4":
                self.update_student()
            elif choice == "5":
                self.delete_person(self.students)
            elif choice == "6":
                self.add_faculty()
            elif choice == "7":
                self.display_records(self.faculties)
            elif choice == "8":
                self.search_person(self.faculties)
            elif choice == "9":
                self.update_faculty()
            elif choice == "10":
                self.delete_person(self.faculties)
            elif choice == "11":
                print("Thank you!")
                break
            else:
                print("Invalid choice!")


college = College()
college.menu()
