#modules -> built-in modules, user-defined modules;
# built-in modules are those that come with Python, while user-defined modules are created by users to organize their code into reusable components.
#import module_name specific_methods
#package -> it is a collection of modules;
#init.py  is used to mark a directory as a package;
#create package -> create a directory with the package name, add an __init__.py file, and place module files inside the directory;

#create module called calculator.py

def add(x, y):
    return x + y
def subtract(x, y):
    return x - y
def multiply(x, y):
    return x * y
def divide(x, y):
    if y==0:
        return "division by zero is not allowed"
    return x / y
def modulus(x, y):
    return x % y
def floor_division(x, y):
    if y==0:
        return "division by zero is not allowed"
    return x // y
