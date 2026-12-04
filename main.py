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
subjects = ('Tamil','English','Maths','Computer','Science')
No_student = int(input("Enter number of students"))
for i in range(No_student):
    try:
        print(f"\n Students Details {i+1}")
        student_id = input("Enter Student ID: ")
        for s in students:
            if s.id == student_id:
                raise ValueError("Duplicate Student ID")
    except ValueError as e:
        print("Error:", e)
    except Exception as e:
        print("Unexpected Error:", e)
    else:
        print("Student Added Successfully")
    finally:
        print("Operation Completed")
        student_name = input("Enter Student Name: ")
        department = input("Enter Department: ")
        year = int(input("Enter Year: "))
        tamil_marks = int(input("tamil marks:"))
        english_marks = int(input("english marks:"))
        maths_marks = int(input("maths marks:"))
        computer_marks = int(input("computer marks:"))
        science_marks = int(input("science marks:"))
        marks = [tamil_marks,english_marks,maths_marks,computer_marks,science_marks]
        feedback = input("Enter Student Feedback: ")
        for mark in marks:
            if mark < 0 or mark > 100:
                raise ValueError("Marks must be between 0 and 100")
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
    Grade ="A+"
elif avg_marks >= 80:
    Grade ="A"
elif avg_marks >= 70:
    Grade ="B"
elif avg_marks >= 60:
    Grade ="C"
elif avg_marks >= 50:
    Grade ="D"
else :
    Grade = "F"
if min(marks) >= 35:
    result = "Pass"
else :
    result = "Fail"
         
print("STUDENT DETAILS")
print("Student ID :", student_id)
print("Student Name :", student_name)
print("Department :", department)
print("Year :", year)
print("Marks:")
print("Tamil :", tamil_marks)
print("English :", english_marks)
print("Maths :", maths_marks)
print("Computer :", computer_marks)
print("Science :", science_marks)
print("Total Marks :", total_marks)
print("Average Marks :", avg_marks)
print("Grade :", Grade)
print("Result :", result)

analyzer = PerformanceAnalyzer(students)
topper = analyzer.get_topper()
if topper:
    print("Topper:", topper.name)
else:
    print("No Students Available")
print("Class Average:", analyzer.class_avg())
student = analyzer.search_student("S101")
if student:
    print("Found:", student.name)
save_to_csv(students)
save_to_json(students)
load_from_csv()
print(load_from_json())
analyze_marks(students)
analyze_students(students)
get_students()
clean_text = preprocess(feedback)
tokens = tokenize_text(clean_text)
filtered_words = remove_stopwords(tokens)
stemmed_words = stem_words(filtered_words)
lemmatized_words = lemmatize_words(filtered_words)
processed_text = " ".join(lemmatized_words)
create_bow(processed_text)
create_tfidf(processed_text)