# Simple Learning Management System (LMS)

class Student:
    def __init__(self, student_id, name):
        self.student_id = student_id
        self.name = name
        self.courses = []

    def enroll(self, course):
        if course not in self.courses:
            self.courses.append(course)
            print(f"{self.name} has been enrolled in {course.title}.")
        else:
            print(f"{self.name} is already enrolled in {course.title}.")

    def show_courses(self):
        if not self.courses:
            print(f"{self.name} is not enrolled in any courses.")
        else:
            print(f"Courses for {self.name}:")
            for c in self.courses:
                print(f" - {c.title}")


class Course:
    def __init__(self, course_id, title):
        self.course_id = course_id
        self.title = title


class LMS:
    def __init__(self):
        self.students = []
        self.courses = []

    def add_student(self, student_id, name):
        student = Student(student_id, name)
        self.students.append(student)
        print(f"Student '{name}' added successfully.")

    def add_course(self, course_id, title):
        course = Course(course_id, title)
        self.courses.append(course)
        print(f"Course '{title}' added successfully.")

    def enroll_student(self, student_id, course_id):
        student = next((s for s in self.students if s.student_id == student_id), None)
        course = next((c for c in self.courses if c.course_id == course_id), None)

        if student and course:
            student.enroll(course)
        else:
            print("Invalid student ID or course ID.")

    def show_all_students(self):
        print("\nList of Students:")
        for s in self.students:
            print(f"- {s.student_id}: {s.name}")

    def show_all_courses(self):
        print("\nList of Courses:")
        for c in self.courses:
            print(f"- {c.course_id}: {c.title}")


# ----- Example Run -----
if __name__ == "__main__":
    lms = LMS()

    # Add students
    lms.add_student(1, "Alice")
    lms.add_student(2, "Bob")

    # Add courses
    lms.add_course(101, "Python Programming")
    lms.add_course(102, "Data Science Basics")

    # Enroll students
    lms.enroll_student(1, 101)
    lms.enroll_student(2, 102)
    lms.enroll_student(1, 102)

    # Display info
    lms.show_all_students()
    lms.show_all_courses()

    # Show individual enrollments
    print()
    for student in lms.students:
        student.show_courses()
