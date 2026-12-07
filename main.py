from student import Student
from Performance_analyzer import PerformanceAnalyzer
from file_handler import *
from numpy_analysis import analyze_marks
from pandas_analysis import analyze_students
from api_handler import *
from NLP.preprocessing import preprocess
from NLP.tokenization import tokenize_text
from NLP.stopwords_handler import remove_stopwords
from NLP.stemming import stem_words
from NLP.lemmatization import lemmatize_words
from NLP.bow import create_bow
from NLP.tfidf import create_tfidf

students = []
subjects = ('Python', 'C', 'Java', 'Networking', 'AIML')
No_student = int(input("Enter number of students: "))

for i in range(No_student):
    try:
        print(f"\nStudents Details {i+1}")
        student_id = input("Enter Student ID: ")
        for s in students:
            if s.id == student_id:
                raise ValueError("Duplicate Student ID")

        student_name = input("Enter Student Name: ")
        department = input("Enter Department: ")
        year = int(input("Enter Year: "))
        python_marks = int(input("Python Marks: "))
        c_marks = int(input("C Marks: "))
        java_marks = int(input("Java Marks: "))
        networking_marks = int(input("Networking Marks: "))
        aiml_marks = int(input("AIML Marks: "))
        marks = [python_marks, c_marks, java_marks, networking_marks, aiml_marks]

        for mark in marks:
            if mark < 0 or mark > 100:
                raise ValueError("Marks must be between 0 and 100")

        feedback = input("Enter Student Feedback: ")

        student_obj = Student(
            student_id,
            student_name,
            department,
            year,
            marks,
            feedback
        )
        students.append(student_obj)

        total_marks = sum(marks)
        avg_marks = total_marks / len(subjects)
        if avg_marks >= 90:
            Grade = "A+"
        elif avg_marks >= 80:
            Grade = "A"
        elif avg_marks >= 70:
            Grade = "B"
        elif avg_marks >= 60:
            Grade = "C"
        elif avg_marks >= 50:
            Grade = "D"
        else:
            Grade = "F"

        result = "Pass" if min(marks) >= 35 else "Fail"

        print("\nSTUDENT DETAILS")
        print("Student ID :", student_id)
        print("Student Name :", student_name)
        print("Department :", department)
        print("Year :", year)
        print("Marks:")
        print("Python :", python_marks)
        print("C :", c_marks)
        print("Java :", java_marks)
        print("Networking :", networking_marks)
        print("AIML :", aiml_marks)
        print("Total Marks :", total_marks)
        print("Average Marks :", avg_marks)
        print("Grade :", Grade)
        print("Result :", result)

    except ValueError as e:
        print("Error:", e)
    except Exception as e:
        print("Unexpected Error:", e)
    else:
        print("Student Added Successfully")
    finally:
        print("Operation Completed")

if students:
    analyzer = PerformanceAnalyzer(students)
    topper = analyzer.get_topper()
    if topper:
        print("\nTopper:", topper.name)
    else:
        print("No Students Available")
    print("Class Average:", analyzer.class_avg())

    student = analyzer.search_student("101")
    if student:
        print("Found:", student.name)

    save_to_csv(students)
    save_to_json(students)
    load_from_csv()
    print(load_from_json())
    analyze_marks(students)
    analyze_students(students)
    get_students()
    all_processed_feedback = []
    for s in students:
        print(f"\n NLP Analysis for {s.name} (ID: {s.id}) ")
        clean_text = preprocess(s.feedback)
        tokens = tokenize_text(clean_text)
        filtered_words = remove_stopwords(tokens)
        stemmed_words = stem_words(filtered_words)
        lemmatized_words = lemmatize_words(filtered_words)
        processed_text = " ".join(lemmatized_words)
        all_processed_feedback.append(processed_text)
        if all_processed_feedback:
            create_bow(all_processed_feedback)
            create_tfidf(all_processed_feedback)
else:
    print("\nNo valid students were added.")