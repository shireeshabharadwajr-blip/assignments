'''
def make_multiplier(factor):
    def multiplier(number):
        return number * factor
    return multiplier

#create two distinct closure instance
double = make_multiplier(2)
triple = make_multiplier(3)
print("double",double)
print("triple",triple)

#call the closure
print("double",double(5))
print("triple",triple(5))

print("inspect the double memory",double.__closure__[0].cell_contents)
print("inspect the triple memory",triple.__closure__[0].cell_contents)

'''

'''
def decorator(function):
    def wrapper():
        print("before function execution")
        function()
        print("after function execution")
    return wrapper

@decorator
'''


'''
def decorator(function):
    def wrapper(a,b):
        print("addition started")
        result = function(a,b)
        print("addition completed")
        return result
    return wrapper

@decorator
def add(a,b):
    return a + b

print(add(10,20))
'''

