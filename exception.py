a=int(input("enter the value to a :"))
b=int(input("enter the value to b:"))

try:
    print(a/b)
except:
    print("since you ran into division by zero")
    b=int(input("enter the value of b:"))
    print(a/b)
finally:
    print("everything is completed now or you are reached end of the program")

try:
    print(x)
except NameError:
    print("variable not defined")
except:
    print("something else went wrong")
    
try:
    number=int(input("enter a number:"))
    result=100/number
    print(result)
except(ValueError,ZeroDivisionError,NameError) as error:
    print("error:",error)

try:
    num=int(input("enter a number:"))
    result=100/num
except ValueError:
    print("Invalid output")
except ZeroDivisionError:
    print("cannot divide by zero")
else:
    print("result",result)

try:
    f=open("student_1.txt","r")
    try:
        f.write("fake data")
    except:
        print("something went wrong when writing to the file")
    finally:
        f.close()
except:
    print("something went wrong when opening the file")

age=int(input("enter age:"))
if age<0:
    raise ValueError("age cannot be negative")
print("age:",age)

marks=int(input("enter marks:"))
if marks<0 or marks>100:
    raise ValueError("marks must be between 0 and 100")

age=18
assert age>=18
print("Eligible")

def calculate_average(marks):
    assert len(marks)>0,"marks list cannot be empty"
    return sum(marks)/len(marks)
marks=[89,78,90,67]
print("Average marks:",calculate_average(marks))

class InvalidMarksError(Exception):
    pass
marks=int(input("enter marks:"))
try:
    if marks<0 or marks>100:
        raise InvalidMarksError("marks must be between 0 and 100")
    print("marks accepted:",marks)
except InvalidMarksError as error:
    print("Error:",error)