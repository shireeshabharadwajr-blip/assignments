from collections import Counter
from datetime import datetime
import random
# Import from your custom package
from student_analytics import calculate_average, calculate_total


def get_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    else:
        return "D"


def main():
    students = {
        "Tarun": [82, 91, 78],
        "Karthik": [65, 72, 68],
        "Chadrika": [91, 95, 89],
        "Trisha": [76, 81, 79],
        "Atul": [88, 84, 92],
    }

    current_date = datetime.now().strftime("%d-%m-%Y")
    print("========================================")
    print("      STUDENT PERFORMANCE ANALYZER      ")
    print("========================================")
    print(f"Report Date: {current_date}\n")

    student_averages = {}
    all_grades = []

    print("--- Individual Student Performance ---")
    for name, marks in students.items():
        # Using functions from our custom package
        total_marks = calculate_total(marks)
        avg_marks = calculate_average(marks)
        
        student_averages[name] = avg_marks
        grade = get_grade(avg_marks)
        all_grades.append(grade)

        print(
            f"• {name:8} | Marks: {marks} | Total: {total_marks} | "
            f"Average: {avg_marks:.2f} | Grade: {grade}"
        )

    highest_student = max(student_averages, key=student_averages.get)
    highest_avg = student_averages[highest_student]
    random_student = random.choice(list(students.keys()))
    grade_counts = Counter(all_grades)

    print("\n----------------------------------------")
    print("           SUMMARY & HIGHLIGHTS         ")
    print("----------------------------------------")
    print(f"🏆 Highest Performer: **{highest_student}** ({highest_avg:.2f})")
    print(f"🎲 Randomly Selected Student: **{random_student}** (Average: {student_averages[random_student]:.2f})")
    
    print("\n📊 Grade Distribution (Counter):")
    for grade, count in sorted(grade_counts.items()):
        print(f"  - Grade {grade}: {count} student(s)")
    print("========================================")


if __name__ == "__main__":
    main()