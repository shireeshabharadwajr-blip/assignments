# andthor
#writing students records to a file
with open("student.txt","w") as file:
    a=int(input("enter the number of students:"))
    for i in range(a):
        roll=input("enter the rool number:")
        name=input("enter the name:")
        course=input("enter the course:")
        marks=input("enter the marks:")
        file.write(f"{roll},{name},{course},{marks}")
print("student recors saved")

print("\n student records")
with open("student.txt","r")as file:
    for line in file:
        roll,name,course,marks =line.strip().split(",")
        print("\n roll number:",roll)
        print("name:",name)
        print("course",course)
        print("marks",marks)
rollsearch=input("enter roll number to search")
with open("student.txt","r") as file:
    for line in file:
        roll,name,course,marks=line.strip().split()
        if roll == rollsearch:
            print("\n student found")
            print("name:",name)
            print("course:",course)
            print("marks:",marks)
            break
    else:
        print("student not found")