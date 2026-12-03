import csv
import json
def save_to_csv(students):
    with open("students.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            "Student ID",
            "Name",
            "Department",
            "Year",
            "Total",
            "Average",
            "Grade",
            "Result"
        ])
        for student in students:
            writer.writerow([
                student.id,
                student.name,
                student.department,
                student.year,
                student.total_marks(),
                round(student.avg_marks(), 2),
                student.assign_grade(),
                student.check_pass_fail()
            ])
            print("Data saved to students.csv")
def save_to_json(students):
    data = []
    for student in students:
        data.append({
            "ID": student.id,
            "Name": student.name,
            "Department": student.department,
            "Year": student.year,
            "Marks": student.marks,
            "Total": student.total_marks(),
            "Average": round(student.avg_marks(), 2),
            "Grade": student.assign_grade(),
            "Result": student.check_pass_fail()
        })
        with open("students.json", "w") as file:
            json.dump(data, file, indent=4)
            print("JSON File Created Successfully")

def load_from_csv():
    try:
        with open("students.csv", "r") as file:
            reader = csv.reader(file)
            for row in reader:
                print(row)
    except FileNotFoundError:
        print("students.csv not found")

def load_from_json():
    with open("students.json", "r") as file:
        data = json.load(file)
    return data