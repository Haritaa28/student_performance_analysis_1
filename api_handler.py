import requests
import pandas as pd
def get_students():
    response = request.get("https://jsonplaceholder.typicode.com/users")
    print("status code:",response.status_code)
    data = response.json()
    print(data)
    df = pd.DataFrame(data)
    print(df.head())

def post_students():
    student_data = {
        "name": "ab",
        "department": "CSE",
        "average": 85
    }
    response = request.get("https://jsonplaceholder.typicode.com/users")
    print("status code:",response.status_code)
    data = response.json()
    print(data)
    df = pd.DataFrame(data)
    print(df.head())
