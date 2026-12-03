def calculate(subjects):
    total = sum(subjects)
    max_marks = len(subjects) * 100
    
    if max_marks == 0:
        return 0.0, "Invalid"
        
    per = (total / max_marks) * 100
    
    if per < 35:
        grade = "Fail"
    elif 35 <= per < 45:
        grade = "C"
    elif 45 <= per < 70:
        grade = "B"
    elif 70 <= per < 80:
        grade = "A"
    elif 80 <= per <= 90:
        grade = "A+"
    else:
        grade = "O"
        
    return per, grade
# Example usage:
# Marks obtained in 4 subjects (out of 100 each)
student_marks = [75, 82, 90, 68]

percentage, final_grade = calculate(student_marks)

print(f"Percentage: {percentage:.2f}%")
print(f"Grade: {final_grade}")