#custom iterators
'''
class Counter:
    def __init__(self,start,end):
        self.current=start
        self.end=end

    def __iter__(self):
        return self
    
    def __next__(self):
        if self.current <= self.end:
            value = self.current
            self.current+=1
            return value
        raise StopIteration

counter_1=Counter(1,5)
print("with iterable object using loop")
for number in counter_1:
    print(number)

print("\n using next() manually instead of loop")
counter_1=Counter(1,5)
print(next(counter_1))
print(next(counter_1))
print(next(counter_1))
'''

'''
def counter(start,end):
    for i in range(start,end+1):
        yield i
    for number in counter(1,5):
        print(number)
'''

'''
def numbers():
    print("starting genrator\n")
    for i in range(1,4):
        print("producing",i)
        yield i
print("creating genrator:")
g=numbers()

print("genrator created\n")
print("requesting first value")
print(next(g))

print("requesting second value")
print(next(g))
'''

'''
def read_log(logs):
    for log in logs:
        yield log

def extract_status(logs):
    for log in logs:
        timestamp,user_id,status=log.split(",")
        yield timestamp,user_id,int(status)

def filter_error(records):
    for timestamp,user_id, status in records:
        if status >=100:
            yield timestamp,user_id,status
logs=["10:01,U101,200","10:02,U102,404","10:03,U103,300","10:04,U104,500"]

data=read_log(logs)
data=extract_status(logs)
errors=filter_error(data)
count=0

for error in errors:
    print(error)
    count+=1

print("total errors".count)
'''

'''
from collections import Counter

sentence="python data science python machine learning data python"
words=sentence.split()
frequency=Counter(words)
print("frequency of words:",frequency)
print("display the next common words:",frequency.most_common)
'''

'''
from collections import defaultdict
students=[("Anita","CSE"),("Rahul","ECE"),("Priya","CSE"),("Arjun","CSE")]
departments=defaultdict(list)
for name,department in students:
    departments[department].append(name)
for department,name in departments.items():
    print(department,":",name)
'''

'''
from collections import deque

students = deque(["siddarth","Ullas","Priya"])
students.append("Triveni")
print("Queue:",students)

student = students.popleft()
students.appendleft("Basavanna")

print("Processing:",student)
student=students.pop()
print("Remaining:",students)
'''

'''
from functools import reduce

numbers=[2,3,4,5]
result=reduce(lambda x,y: x*y,numbers)

print("Products:",result)
'''

'''
from functools import partial

def calculate_price(price, tax_rate):
    return price +(price * tax_rate / 100)

gst_is=partial(calculate_price, tax_rate=18)

print("Laptop Price:",gst_is(50000))
print("Phone price:",gst_is(20000))

'''



'''
from itertools import count

serial=count(100)

for i in range(5):
    print(next(serial))

'''


'''
from itertools import cycle
lights=cycle(["RED","GREEN","YELLOW"])

for i in range(8):
    print(next(lights))

'''


'''
from itertools import chain

cse=["Suresh","Mahesh"]
ece=["harish","Reena"]
ise=["meena","teena"]

students=chain(cse,ece,ise)
for student in students:
    print(student)

'''


'''
from itertools import combinations
students=["Sinchana","Anith","Chiranth","Vishwa"]
groups=combinations(students,3)

for group in groups:
    print(group)

'''


'''
from itertools import permutations
students=["A","B","C"]

for arrangements in permutations(students):
    print(arrangements)

'''


'''
from itertools import product

size=["S","M","L"]
colors=["Red","Blue"]

for item in product(size,colors):
    print(item)

'''

'''
import math
x1, y1 = 2,3
x2, y2 = 7,9

distance=math.sqrt((x2-x1)**2 +(y2-y1)**2)
distance_1=max(abs(x2-x1),abs(y2-y1))
distance_2=abs(x2-x1)+abs(y2-y1)
print("Distance:",distance)
print("Distance_1:",distance_1)
print("Distance_2:",distance_2)

'''

'''
import math
a=16
b=20
num=7.9

print(f"Power of {a}*{b}",pow)

'''

'''
import math

x=100
print("natural logorithm(base e)",math.log(x))
print("natural logorithm(base 10)",math.log(100,10))
print("natural logorithm(base 2)",math.log(100,2))

'''



