# #iterators
# num=[10,20,30,40,50]
# for n in num:   #the for loop can traverse through iterable objects like list, tuple, dictionary, set, and string
    
#     print(n)


# num=[10,20,30,40,50]
# _iteration=iter(num)  #iter() function is used to create an iterator object from an iterable object like list, tuple, dictionary, set, and string
# while True:
#     try:
#         n=next(_iteration)  #next() function is used to get the next item from the iterator object
#         print(n)
#     except StopIteration:  #StopIteration exception is raised when there are no more items in the iterator object
#         break #cleanly exit the loop when there are no more items in the iterator object

#iteration is powered by the iterator protocol, which consists of two methods: __iter__() and __next__(). The __iter__() method returns the iterator object itself, and the __next__() method returns the next value from the iterator. When there are no more items to return, __next__() raises a StopIteration exception to signal that the iteration is complete.

#attributes of iterator object
#iterator stateful object that produce the next value when you call next() on it. It keeps track of its current position in the iterable object, so that it can return the next value each time you call next(). This allows you to iterate over the same iterable object multiple times, without having to create a new iterator object each time.
#resuseability:single-use only

# num=[10,20,30]
# itr=iter(num)
# print(iter(num))

# print(next(itr))
# print(next(itr))
# print(next(itr))    
# print(next(itr))


#iterator does not need to store the data
#it is a temporary pointer

#protocol
# __iter__()
#__next__()


# my_list=['A','B']
# for i in my_list:
#     for j in my_list:
#         print(i,j)

'''
class EvenNumbers:
    def __init__(self, start, end):
        self.current = start
        self.end = end

        if self.current % 2 != 0:
            self.current += 1
    def __iter__(self):
        return self
    def __next__(self):

        if self.current <= self.end:
            value = self.current
            self.current += 2
            return value
        raise StopIteration

obj = EvenNumbers(2, 10)

print("Using next() function:")
print(next(obj))
print(next(obj))
print(next(obj))  # Output: 2
for number in obj:
    print(number)
'''
class Marks:
    def __init__(self, marks):
        self.marks = marks
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index < len(self.marks):
            value = self.marks[self.index]
            self.index += 1
            return value
        raise StopIteration
    def total(self):
        return sum(self.marks)

    def average(self):
        return sum(self.marks) / len(self.marks)

student_marks = Marks[78, 85, 91, 67, 88]
print("Display students marks with next() without using loop")
print(next(student_marks))
print(next(student_marks))
print(next(student_marks))
print(next(student_marks))

print("Display students marks with iterable object using loop")
for mark in student_marks:
    print(mark)

print("\nTotal Marks: ",student_marks.total())
print("\nAverage :",student_marks.average())




