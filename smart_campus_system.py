import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# LAB 1: Student Registration & Grade Evaluation
# ==========================================
def student_registration():
    print("\n--- [Lab 1] Student Registration ---")
    name = input("Enter student name: ")
    try:
        score = float(input("Enter exam score (0-100): "))
        if 90 <= score <= 100:
            grade, remark = "A", "Excellent"
        elif score >= 75:
            grade, remark = "B", "Very Good"
        elif score >= 60:
            grade, remark = "C", "Good"
        elif score >= 40:
            grade, remark = "D", "Average"
        else:
            grade, remark = "F", "Needs Improvement"
        
        print(f"\nReport: {name} | Score: {score} | Grade: {grade} | Remark: {remark}")
    except ValueError:
        print("Invalid score input!")

# ==========================================
# LAB 2: Course Enrollment Management
# ==========================================
def course_enrollment():
    print("\n--- [Lab 2] Course Enrollment ---")
    courses = []
    max_courses = 5
    while len(courses) < max_courses:
        course_name = input(f"Enter course {len(courses)+1} name (or 'done'): ")
        if course_name.lower() == 'done': break
        
        credit_input = input("Enter credit value: ")
        if not credit_input.isdigit():
            print("Invalid credit! Skipping...")
            continue
        
        credits = int(credit_input)
        if credits <= 0:
            print("Credits must be positive! Skipping...")
            continue
            
        courses.append((course_name, credits))
        print(f"Added: {course_name} ({credits} credits)")
    
    print("\nEnrollment Report:")
    for c, cr in courses:
        print(f"- {c}: {cr} credits")

# ==========================================
# LAB 3: Student Record Data Management
# ==========================================
def manage_records():
    print("\n--- [Lab 3] Record Management & Event Analysis ---")
    students = [
        {"name": "Priya", "age": 20, "grades": [85, 90, 78]},
        {"name": "Rahul", "age": 21, "grades": [72, 88, 91]},
        {"name": "Anita", "age": 19, "grades": [95, 89, 92]}
    ]
    for s in students:
        print(f"Name: {s['name']}, Age: {s['age']}, Avg Grade: {sum(s['grades'])/len(s['grades']):.2f}")
    
    event_A = {"Priya", "Rahul", "Anita", "Kiran"}
    event_B = {"Rahul", "Anita", "Sneha"}
    print(f"\nCommon Participants: {event_A & event_B}")
    print(f"All Participants: {event_A | event_B}")

# ==========================================
# LAB 4: Sorting & Searching Student IDs
# ==========================================
def sorting_searching():
    print("\n--- [Lab 4] Sorting & Searching ---")
    ids = [105, 102, 110, 108, 101, 115]
    print(f"Original IDs: {ids}")
    
    # Bubble Sort
    sorted_ids = ids.copy()
    n = len(sorted_ids)
    for i in range(n):
        for j in range(0, n-i-1):
            if sorted_ids[j] > sorted_ids[j+1]:
                sorted_ids[j], sorted_ids[j+1] = sorted_ids[j+1], sorted_ids[j]
    print(f"Sorted IDs: {sorted_ids}")
    
    target = int(input("Enter Student ID to search: "))
    # Binary Search
    low, high, found = 0, len(sorted_ids)-1, -1
    while low <= high:
        mid = (low + high) // 2
        if sorted_ids[mid] == target:
            found = mid
            break
        elif sorted_ids[mid] < target: low = mid + 1
        else: high = mid - 1
    
    if found != -1: print(f"ID {target} found at index {found}")
    else: print("ID not found.")

# ==========================================
# LAB 5: Fee Calculation using Functions
# ==========================================
def calculate_fee(tuition, hostel=0, transport=0):
    return tuition + hostel + transport

def fee_module():
    print("\n--- [Lab 5] Fee Calculation ---")
    try:
        t = float(input("Enter Tuition Fee: "))
        h = float(input("Enter Hostel Fee (0 if none): "))
        tr = float(input("Enter Transport Fee (0 if none): "))
        print(f"Total calculated fee: {calculate_fee(t, h, tr)}")
    except ValueError:
        print("Invalid fee input!")

# ==========================================
# LAB 6: File Handling
# ==========================================
def file_management():
    print("\n--- [Lab 6] File Handling ---")
    filename = "campus_records.txt"
    with open(filename, "w") as f:
        f.write("ID,Name,Marks\n101,Arjun,85\n102,Meera,92\n103,Ravi,76\n")
    print(f"Records written to {filename}")
    
    print("Reading and generating report...")
    with open(filename, "r") as f:
        lines = f.readlines()[1:]
        for line in lines:
            parts = line.strip().split(",")
            print(f"ID: {parts[0]} | Name: {parts[1]} | Marks: {parts[2]}")

# ==========================================
# LAB 7: Directory Scanning & Exception Handling
# ==========================================
class EmptyFolderError(Exception): pass

def scan_module():
    print("\n--- [Lab 7] Directory Scanning ---")
    path = input("Enter directory path to scan (default '.'): ") or "."
    try:
        if not os.path.exists(path): raise FileNotFoundError("Path does not exist")
        for root, dirs, files in os.walk(path):
            print(f"Folder: {os.path.basename(root)}/ - Files: {files}")
            if not files and not dirs: raise EmptyFolderError(f"Empty folder: {root}")
    except Exception as e:
        print(f"Error: {e}")

# ==========================================
# LAB 8: Performance Analytics
# ==========================================
def analytics_module():
    print("\n--- [Lab 8] Performance Analytics ---")
    csv_file = "student_performance.csv"
    # Create sample CSV if missing
    if not os.path.exists(csv_file):
        data = {
            "Name": ["Arjun", "Meera", "Ravi", "Anita", "Kiran"],
            "Math": [85, 92, 78, 89, 70],
            "Science": [88, 95, 80, 85, 75],
            "English": [82, 90, 75, 88, 72]
        }
        pd.DataFrame(data).to_csv(csv_file, index=False)
        print("Sample CSV created.")
    
    try:
        df = pd.read_csv(csv_file)
        print("\nSummary Statistics:\n", df.describe())
        
        # NumPy Operations
        scores = df[["Math", "Science", "English"]].to_numpy()
        mean_scores = np.mean(scores, axis=0)
        print(f"\nMean Scores (M, S, E): {mean_scores}")
        
        # Visualizations
        plt.figure(figsize=(10, 5))
        plt.subplot(1, 2, 1)
        plt.bar(["Math", "Science", "English"], mean_scores, color=['blue', 'green', 'red'])
        plt.title("Avg Subject Scores")
        
        plt.subplot(1, 2, 2)
        df.plot(x="Name", y=["Math", "Science", "English"], kind="bar", ax=plt.gca())
        plt.title("Student Comparison")
        plt.tight_layout()
        plt.show()
    except Exception as e:
        print(f"Analytics Error: {e}")

# ==========================================
# MAIN DASHBOARD (INTEGRATION)
# ==========================================
def main():
    while True:
        print("\n" + "="*40)
        print("   SMART CAMPUS INFORMATION SYSTEM   ")
        print("="*40)
        print("1. Student Registration & Grades")
        print("2. Course Enrollment Management")
        print("3. Student Record & Participation")
        print("4. ID Sorting & Searching")
        print("5. Fee Calculation")
        print("6. File-based Academic Records")
        print("7. Directory Scanning")
        print("8. Performance Analytics (Charts)")
        print("0. Exit")
        
        choice = input("\nSelect a module (0-8): ")
        
        if choice == '1': student_registration()
        elif choice == '2': course_enrollment()
        elif choice == '3': manage_records()
        elif choice == '4': sorting_searching()
        elif choice == '5': fee_module()
        elif choice == '6': file_management()
        elif choice == '7': scan_module()
        elif choice == '8': analytics_module()
        elif choice == '0':
            print("Exiting system. Goodbye!")
            break
        else:
            print("Invalid choice, please try again.")

if __name__ == "__main__":
    main()
