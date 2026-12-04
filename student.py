class Student:

    def __init__(self, id, name, department, year, marks,feedback):
        self.id = id
        self.name = name
        self.department = department
        self.year = year
        self.marks = marks
        self.feedback = feedback

    def total_marks(self):
        return sum(self.marks)

    def avg_marks(self):
        return self.total_marks() / len(self.marks)

    def assign_grade(self):
        avg = self.avg_marks()

        if avg >= 90:
            return "A+"
        elif avg >= 80:
            return "A"
        elif avg >= 70:
            return "B"
        elif avg >= 60:
            return "C"
        elif avg >= 50:
            return "D"
        else:
            return "F"

    def check_pass_fail(self):
        if min(self.marks) >= 35:
            return "Pass"
        return "Fail"