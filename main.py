import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

students = []
courses = {}

# =========================
# GRADE EVALUATION
# =========================
def evaluate_grade(score):

    if score >= 90:
        return "A", "Excellent"

    elif score >= 75:
        return "B", "Very Good"

    elif score >= 60:
        return "C", "Good"

    elif score >= 40:
        return "D", "Average"

    else:
        return "F", "Needs Improvement"


# =========================
# STUDENT REGISTRATION
# =========================
def register_student():

    student_id = int(input("Enter Student ID: "))
    name = input("Enter Student Name: ")
    age = int(input("Enter Age: "))
    score = float(input("Enter Exam Score: "))

    grade, remark = evaluate_grade(score)

    student = {
        "id": student_id,
        "name": name,
        "age": age,
        "score": score,
        "grade": grade,
        "remark": remark
    }

    students.append(student)

    print("\nStudent Registered Successfully!")
    print("Grade:", grade)
    print("Remark:", remark)


# =========================
# COURSE ENROLLMENT
# =========================
def enroll_courses():

    sid = int(input("Enter Student ID: "))

    course_list = []

    max_courses = 5

    while True:

        if len(course_list) >= max_courses:
            print("Maximum courses reached!")
            break

        course = input("Enter Course Name (or done): ")

        if course.lower() == "done":
            break

        credit = input("Enter Credits: ")

        if not credit.isdigit():
            print("Invalid credits!")
            continue

        credit = int(credit)

        if credit <= 0:
            print("Credits must be positive!")
            continue

        course_list.append((course, credit))

    courses[sid] = course_list

    print("Courses Added Successfully!")


# =========================
# DISPLAY STUDENTS
# =========================
def display_students():

    if not students:
        print("No student records found!")
        return

    print("\n===== STUDENT RECORDS =====")

    for s in students:

        print(f"""
ID      : {s['id']}
Name    : {s['name']}
Age     : {s['age']}
Score   : {s['score']}
Grade   : {s['grade']}
Remark  : {s['remark']}
""")

        if s['id'] in courses:

            print("Courses:")

            for c in courses[s['id']]:
                print(" -", c[0], "| Credits:", c[1])

        print("-" * 40)


# =========================
# SORT STUDENT IDS
# =========================
def sort_student_ids():

    ids = [s["id"] for s in students]

    n = len(ids)

    for i in range(n):
        for j in range(0, n-i-1):

            if ids[j] > ids[j+1]:

                ids[j], ids[j+1] = ids[j+1], ids[j]

    print("Sorted Student IDs:", ids)


# =========================
# SEARCH STUDENT
# =========================
def search_student():

    target = int(input("Enter Student ID to Search: "))

    for s in students:

        if s["id"] == target:

            print("\nStudent Found!")
            print(s)
            return

    print("Student Not Found!")


# =========================
# FEE CALCULATION
# =========================
def calculate_fee():

    tuition = float(input("Enter Tuition Fee: "))
    hostel = float(input("Enter Hostel Fee: "))
    transport = float(input("Enter Transport Fee: "))

    total = tuition + hostel + transport

    print("Total Fee =", total)


# =========================
# FILE HANDLING
# =========================
def save_to_file():

    with open("student_records.txt", "w") as file:

        file.write("ID,Name,Age,Score,Grade\n")

        for s in students:

            file.write(
                f"{s['id']},{s['name']},{s['age']},{s['score']},{s['grade']}\n"
            )

    print("Records saved successfully!")


def read_from_file():

    try:

        with open("student_records.txt", "r") as file:

            print("\n===== FILE RECORDS =====")

            for line in file:
                print(line.strip())

    except FileNotFoundError:
        print("File not found!")


# =========================
# DIRECTORY SCANNING
# =========================
class EmptyFolderError(Exception):
    pass


def scan_directory():

    path = input("Enter Directory Path: ")

    try:

        if not os.path.exists(path):
            raise FileNotFoundError("Invalid Path!")

        for root, dirs, files in os.walk(path):

            level = root.replace(path, "").count(os.sep)

            indent = " " * 4 * level

            print(f"{indent}{os.path.basename(root)}/")

            subindent = " " * 4 * (level + 1)

            for f in files:
                print(f"{subindent}{f}")

            if not files and not dirs:
                raise EmptyFolderError("Empty Folder Found!")

    except FileNotFoundError as e:
        print(e)

    except EmptyFolderError as e:
        print(e)

    except Exception as e:
        print("Unexpected Error:", e)


# =========================
# PERFORMANCE ANALYSIS
# =========================
def performance_analysis():

    try:

        data = []

        for s in students:

            data.append([
                s["name"],
                s["score"],
                np.random.randint(50, 100),
                np.random.randint(50, 100)
            ])

        df = pd.DataFrame(
            data,
            columns=["Name", "Math", "Science", "English"]
        )

        df.to_csv("student_performance.csv", index=False)

        print("\n===== DATA =====")
        print(df)

        print("\n===== STATISTICS =====")
        print(df.describe())

        scores = df[["Math", "Science", "English"]].to_numpy()

        mean_scores = np.mean(scores, axis=0)

        print("\nMean Scores:")
        print(mean_scores)

        subjects = ["Math", "Science", "English"]

        plt.bar(subjects, mean_scores)

        plt.title("Average Subject Scores")

        plt.show()

        df.plot(x="Name", y=["Math", "Science", "English"], kind="bar")

        plt.title("Student Performance")

        plt.show()

    except Exception as e:
        print("Error:", e)


# =========================
# MAIN MENU
# =========================
while True:

    print("""
======== SMART CAMPUS SYSTEM ========

1. Register Student
2. Enroll Courses
3. Display Students
4. Sort Student IDs
5. Search Student
6. Fee Calculation
7. Save Records to File
8. Read Records from File
9. Scan Directory
10. Performance Analysis
11. Exit

=====================================
""")

    choice = input("Enter Choice: ")

    if choice == "1":
        register_student()

    elif choice == "2":
        enroll_courses()

    elif choice == "3":
        display_students()

    elif choice == "4":
        sort_student_ids()

    elif choice == "5":
        search_student()

    elif choice == "6":
        calculate_fee()

    elif choice == "7":
        save_to_file()

    elif choice == "8":
        read_from_file()

    elif choice == "9":
        scan_directory()

    elif choice == "10":
        performance_analysis()

    elif choice == "11":
        print("Exiting System...")
        break

    else:
        print("Invalid Choice!")


        