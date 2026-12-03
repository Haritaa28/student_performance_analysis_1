import pandas as pd
def analyze_students(students):
    data = []
    for student in students:
        data.append({
            "ID": student.id,
            "Name": student.name,
            "Department": student.department,
            "Year": student.year,
            "Average": round(student.avg_marks(), 2),
            "Grade": student.assign_grade(),
            "Result": student.check_pass_fail()
        })
        df = pd.DataFrame(data)
        print(df.head())
        print(df.sort_values("Average", ascending=False).head(1))
        print(df[df["Result"] == "Fail"])