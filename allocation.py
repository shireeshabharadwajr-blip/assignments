from collections import defaultdict
from datetime import datetime
import functools
import itertools
import random


def main():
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

    # 1. Group students by department using defaultdict
    dept_groups = defaultdict(list)
    for student in students_data:
        dept_groups[student["dept"]].append(student)

    # Show available departments to the user
    available_depts = list(dept_groups.keys())
    print("Available Departments:", ", ".join(available_depts))

    # Accept department from user
    target_dept = input("Enter department name: ").strip()
    
    # Check if the department exists (case-insensitive search helper)
    matched_dept = next((dept for dept in available_depts if dept.lower() == target_dept.lower()), None)
    
    if not matched_dept:
        print(f"Error: Department '{target_dept}' not found in the dataset.")
        return

    target_dept = matched_dept
    dept_students = dept_groups[target_dept]

    # Accept team size from user
    try:
        user_input = input("Enter desired team size (default 3): ").strip()
        team_size = int(user_input) if user_input else 3
    except ValueError:
        print("Invalid input for team size. Defaulting to 3.")
        team_size = 3

    if len(dept_students) < team_size:
        print(f"\nNot enough students in {target_dept} for team size {team_size}. (Available: {len(dept_students)})")
        return

    # 2. Generate possible teams using itertools.combinations()
    possible_teams = list(itertools.combinations(dept_students, team_size))

    # 3. Randomly select a team using random.sample()
    selected_team = random.sample(possible_teams, 1)[0]

    # 4. Calculate the team's total marks using functools.reduce()
    total_marks = functools.reduce(
        lambda acc, student: acc + student["marks"], selected_team, 0
    )

    # 5. Calculate average marks
    average_marks = total_marks / team_size

    # 6. Record the allocation date using datetime
    allocation_date = datetime.now().strftime("%d-%m-%Y")

    # Display final output format
    print("\n= PROJECT TEAM ALLOCATION")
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