from collections import Counter
from datetime import date
from functools import reduce
import random
import statistics

# Given student marks[cite: 1]
students = {
    "Tarun": [82, 91, 78],
    "Karthik": [65, 72, 68],
    "Chadrika": [91, 95, 89],
    "Trisha": [76, 81, 79],
    "Atul": [88, 84, 92],
}

print("=== STUDENT PERFORMANCE ANALYZER ===")

# Display the current date[cite: 1]
print(f"Current Date: {date.today()}\n")

student_averages = {}

print("Student Averages & Total Marks:")
for name, marks in students.items():
  # Calculate total marks using reduce()[cite: 1]
  total_marks = reduce(lambda x, y: x + y, marks)
  # Calculate each student's average[cite: 1]
  avg = statistics.mean(marks)
  student_averages[name] = avg
  print(f"- {name}: Average = {avg:.2f}, Total = {total_marks}")

# Find the highest average[cite: 1]
highest_student = max(student_averages, key=student_averages.get)
print(
    f"\nHighest Average: {highest_student} with {student_averages[highest_student]:.2f}"
)

# Randomly select one student[cite: 1]
random_student = random.choice(list(students.keys()))
print(f"Randomly Selected Student: {random_student}")

# Use Counter to classify grades[cite: 1]
grades = []
for avg in student_averages.values():
  if avg >= 90:
    grades.append("Grade A")
  elif avg >= 80:
    grades.append("Grade B")
  else:
    grades.append("Grade C")

grade_counts = Counter(grades)
print("\nGrade Classification Count:")
for grade, count in grade_counts.items():
  print(f"- {grade}: {count}")
  