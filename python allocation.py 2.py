from collections import defaultdict
from datetime import datetime
import functools
import itertools
import random
import sys


def main():
  # 7. Accept team size from the command line (e.g., python allocation.py 3)[cite: 2]
  if len(sys.argv) > 1:
    try:
      team_size = int(sys.argv[1])
    except ValueError:
      team_size = 3
  else:
    team_size = 3

  # Sample student dataset across different departments
  students_data = [
      {"name": "Anita", "dept": "CSE", "marks": 85},
      {"name": "Rahul", "dept": "CSE", "marks": 78},
      {"name": "Priya", "dept": "CSE", "marks": 92},
      {"name": "Kiran", "dept": "CSE", "marks": 80},
      {"name": "Aman", "dept": "AI", "marks": 88},
      {"name": "Sneha", "dept": "AI", "marks": 90},
      {"name": "Rohit", "dept": "AI", "marks": 75},
      {"name": "Neha", "dept": "AI", "marks": 82},
      {"name": "Vikram", "dept": "Data Science", "marks": 79},
      {"name": "Pooja", "dept": "Data Science", "marks": 95},
      {"name": "Arjun", "dept": "Cyber Security", "marks": 84},
      {"name": "Divya", "dept": "Cyber Security", "marks": 89},
  ]

  # 1. Group students by department using defaultdict[cite: 2]
  dept_groups = defaultdict(list)
  for student in students_data:
    dept_groups[student["dept"]].append(student)

  target_dept = "CSE"
  dept_students = dept_groups[target_dept]

  if len(dept_students) < team_size:
    print(f"Not enough students in {target_dept} for team size {team_size}.")
    return

  # 2. Generate possible teams using itertools.combinations()[cite: 2]
  possible_teams = list(itertools.combinations(dept_students, team_size))

  # 3. Randomly select a team using random.sample()[cite: 2]
  selected_team = random.sample(possible_teams, 1)[0]

  # 4. Calculate the team's total marks using functools.reduce()[cite: 2]
  total_marks = functools.reduce(
      lambda acc, student: acc + student["marks"], selected_team, 0
  )

  # 5. Calculate average marks[cite: 2]
  average_marks = total_marks / team_size

  # 6. Record the allocation date using datetime[cite: 2]
  allocation_date = datetime.now().strftime("%d-%m-%Y")

   #Display final output format[cite: 2]
  print("= PROJECT TEAM ALLOCATION")
  print(f"Team Size: {team_size}")
  print(f"Allocation Date: {allocation_date}")
  print(f"Department: {target_dept}")
  print("Selected Team:")
  for i, student in enumerate(selected_team, 1):
    print(f"{i}. {student['name']} - {student['marks']}")
  print(f"Total Marks: {total_marks}")
  print(f"Average Marks: {average_marks:.2f}")


if __name__ == "__main__":
  main()