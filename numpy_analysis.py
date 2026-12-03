import numpy as np

def analyze_marks(students):
    all_marks = []
    for student in students:
        all_marks.extend(student.marks)
    marks_array = np.array(all_marks)

    print("Highest Mark :", np.max(marks_array))
    print("Lowest Mark :", np.min(marks_array))
    print("Overall Class Average :", np.mean(marks_array))
    print("Standard Deviation :", np.std(marks_array))