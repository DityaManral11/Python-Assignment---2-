# Name: Ditya
# Date: 2025-12-05
# Project: GradeBook Analyzer

import csv
from collections import Counter

# -------------------------------
# STEP 2A: Manual Input Function
# -------------------------------
def manual_input():
    marks = {}
    n = int(input("Enter number of students: "))
    for i in range(n):
        name = input(f"Enter name of student {i+1}: ")
        score = int(input(f"Enter marks of {name}: "))
        while score < 0 or score > 100:
            print("Marks must be between 0 and 100. Please enter again.")
            score = int(input(f"Enter marks of {name}: "))
        marks[name] = score
    return marks

# -----------------------------------
# STEP 2B: CSV Input Function
# -----------------------------------
def load_csv(path):
    marks = {}
    with open(path, newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            name = row["Name"]
            score = int(row["Marks"])
            marks[name] = score
    return marks

# -----------------------------------
# Step 4: Grade Assignment
# -----------------------------------
def assign_grades(marks):
    grades = {}
    for name, score in marks.items():
        if score >= 90:
            grades[name] = "A"
        elif score >= 80:
            grades[name] = "B"
        elif score >= 70:
            grades[name] = "C"
        elif score >= 60:
            grades[name] = "D"
        else:
            grades[name] = "F"
    return grades

# -----------------------------------
# Grade Distribution
# -----------------------------------
def grade_distribution(grades):
    dist = Counter(grades.values())
    print("\nGrade Distribution:")
    for grade in ["A","B","C","D","F"]:
        print(f"{grade}: {dist.get(grade,0)}")

# -----------------------------------
# Pass / Fail List
# -----------------------------------
def pass_fail_list(marks):
    passed = [name for name, score in marks.items() if score >= 40]
    failed = [name for name, score in marks.items() if score < 40]
    print("\nPassed Students:", passed)
    print("Failed Students:", failed)
    return passed, failed

# -----------------------------------
# Print Result Table
# -----------------------------------
def print_table(marks, grades):
    print("\n================== Result Table ==================")
    print(f"{'Name':15}{'Marks':10}{'Grade':10}")
    print("-" * 40)
    for name in marks:
        print(f"{name:15}{marks[name]:10}{grades[name]:10}")
    print("===================================================")

# -----------------------------------
# Statistics Functions
# -----------------------------------
def calculate_average(marks):
    values = list(marks.values())
    return sum(values)/len(values)

def calculate_median(marks):
    values = sorted(marks.values())
    n = len(values)
    if n % 2 == 1:
        return values[n // 2]
    else:
        return (values[n//2 - 1] + values[n//2])/2

def find_max_score(marks):
    max_score = max(marks.values())
    toppers = [name for name, score in marks.items() if score == max_score]
    return max_score, toppers

def find_min_score(marks):
    min_score = min(marks.values())
    lowest = [name for name, score in marks.items() if score == min_score]
    return min_score, lowest

# -----------------------------------
# Main Menu
# -----------------------------------
def main_menu():
    marks = {}

    while True:
        print("\n===== GradeBook Analyzer =====")
        print("1) Manual Entry")
        print("2) Load from CSV")
        print("3) Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            marks = manual_input()
            print("\nData Loaded Successfully (Manual Entry)")

        elif choice == "2":
            path = input("Enter CSV file path: ")
            marks = load_csv(path)
            print("\nData Loaded Successfully (CSV)")

        elif choice == "3":
            print("Exiting program...")
            break

        else:
            print("Invalid choice! Please enter 1, 2 or 3.")
            continue

        # After marks are loaded, calculate grades and statistics
        grades = assign_grades(marks)
        avg = calculate_average(marks)
        med = calculate_median(marks)
        mx, toppers = find_max_score(marks)
        mn, lowest = find_min_score(marks)

        # Display results
        print_table(marks, grades)
        grade_distribution(grades)
        pass_fail_list(marks)
        print("\nStatistics:")
        print("Average:", avg)
        print("Median:", med)
        print("Max Score:", mx, toppers)
        print("Min Score:", mn, lowest)

# Run program
main_menu()
