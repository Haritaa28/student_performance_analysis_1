from student import Student
class PerformanceAnalyzer:

    def __init__(self, students):
        self.students = students

    def get_topper(self):

        if not self.students:
            return None

        return max(self.students, key=lambda s: s.avg_marks())

    def class_avg(self):

        if not self.students:
            return 0

        total = 0

        for s in self.students:
            total += s.avg_marks()

        return total / len(self.students)

    def search_student(self, student_id):

        for s in self.students:

            if s.id == student_id:
                return s

        return None

    def display(self):

        topper = self.get_topper()

        if topper:
            print("Topper :", topper.name)
            print("Topper Average :", round(topper.avg_marks(), 2))

        print("Class Average :", round(self.class_avg(), 2))

        student_id = input("Enter Student ID to Search : ")

        student = self.search_student(student_id)

        if student:
            print("Student Found")
            print("ID :", student.id)
            print("Name :", student.name)
            print("Department :", student.department)
            print("Year :", student.year)
            print("Total Marks :", student.total_marks())
            print("Average Marks :", round(student.avg_marks(), 2))
            print("Grade :", student.assign_grade())
            print("Result :", student.check_pass_fail())
        else:
            print("Student Not Found")