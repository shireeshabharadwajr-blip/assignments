marks=list(input("enter the marks:").split(","))
updated_marks=[]
for item in marks:
    try:
        updated_marks.append(int(item))
    except ValueError:
        print(f"Error: {item} is not a valid number")
print("updated marks list:",updated_marks)



