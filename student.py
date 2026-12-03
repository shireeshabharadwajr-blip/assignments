def student(name,age,course):
        print("My name is",name)
        print("My age is",age)
        print("I am studying",course)

student("Alice", 20, "Computer Science")
print()

def student(name,age,course):
        print("name",name)
        print("age",age)
        print("course",course)

student(course="MCA",name="Divya",age=22)
print()
student("Shreya",21,"MCA")
print()

def student_details(**details):
        for key,value in details.items():
                print(key,":",value)

student_details(name="Rahul",age=22,course="MCA",Semester=2)
print()


def student(*subjects,**details):
        print("Subjects:")
        for subject in subjects:
                print("- ",subject)
                print("\student Details:")
                for key,value in details.items():
                        print(key,":",value)

student("Python","DBMS","Machine Learning",name="Rahul",semester=2)
print()

def add_print(a,b):
        print(a+b)
def add_return(a,b):
        return a+b
result1=add_print(30,100)
print("result of print",result1)

result2=add_return(10,20)
print("result of return",result2)
print()

def result(marks):
        total=sum(marks)
        percentage=(total/len(marks))
        return total,percentage

marks=[85,90,78,88,92]
total,percentage=result(marks)

print("Total :",total)
print("Percentage :",percentage)
print()

balance=1000

def deposit(amount):
        global balance
        balance += amount

deposit=5000
print("Balance:",balance)
print()
n=5
def fact(n):
        if n==0 or n==1:
                return 1
        else:
                return n*fact(n-1)
print("Factorial of",n,"is",fact(n))

