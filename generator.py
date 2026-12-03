# Generator 
'''
 def counter(start, end):
     for i in range(start, end + 1):
         yield i

for number in counter(1, 5):
    print(number)

'''


'''
genarator functions looks exactly like a formal function,but it uses the yeild keyword instead of return
'''

'''
def square_number(n):
    for i in range(1, n+1):
        yield i * i
print("with using loop:")
for number in square_number(5):#iterable object ->number
    print(number)
print("using next()")
gen=square_number(5)

print(next(gen))#iterator object
print(next(gen))
print(next(gen))

'''

#def prime_number(n):

#generator expression:
'''
numbers= (x * x for x in  range(1,21) if x %2==0)

for number in numbers:
    print(number)
print(type(numbers))
'''
#filter student marks

'''
marks = [65, 78, 98, 90, 87, 78]
highest = (mark for mark in marks if mark > 75) #genertaor / [] list
#highest = [mark for mark in marks if mark > 75] 
for mark in highest:
    print(mark)
print(type(highest)) 
'''

'''
#lazy evaluation - usage - memory utilization
def numbers():
    print("starting genartors\n")
    for i in range(1,4):
        print("producing",i)
        yield i

print("creating genartor")
g=numbers()

print("genataor created")
print("requesting first value\n")
print(next(g))

print("genataor created")
print("requesting second value\n")
print(next(g))

print("genataor created")
print("requesting third value\n")
print(next(g))
'''
