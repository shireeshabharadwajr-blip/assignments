#debugging techniques
#print("Debugging techniques in Python")
#1.asserting
#2.logging
#3.exception
#4.call stack method
#5.pdb (Python Debugger)

#debugging is the process of identifying and fixing errors or bugs in a program's code. 
#It is an essential part of the software development lifecycle, 
#ensuring that the code behaves as expected and meets the desired functionality.
#Debugging techniques help developers to systematically analyze their code, identify issues
#implement solutions to improve the overall quality and reliability of the software.

#input error
#output error
#runtime error
#syntax error
#functioncallerror

#assertion
#an assertion is a statement that checks if a condition is true. If the condition is false, 
# an AssertionError is raised, indicating that there is a problem in the code.
#  Assertions are often used during development and testing to catch bugs early.

# def calculate_average(numbers):
#     assert len(numbers) > 0, "The list should not be empty."
#     return sum(numbers) / len(numbers)
# numbers=[10,20,-10,30,-1]
# print(calculate_average(numbers))

#logging
#logging is a module the record information about the program's execution, such as errors, warnings, and informational messages.
# It allows developers to track the flow of the program and identify issues without interrupting its execution

#level-purpose
#debug-detailed information of debugging
#error-general error messages
#Info
#warning
#critical

# import logging
# logging.basicConfig(level=logging.DEBUG,#set the minimum logging level to DEBUG
#                     format='%(levelname)s - %(message)s')#this determine how the log messages are formatted. In this case, it includes the log level and the message itself.
# logging.debug("Program started")#print program started
# logging.info("enter your age:")
# age = int(input())
# logging.info(f"Age entered:{age}")
# if age<=18:
#     logging.warning("age entered is less than eligible criteria")
# logging.debug("Program ended")#print program ended

#python debugger (pdb)
#pdb is a built-in module in Python that provides an interactive debugging environment.
#called with pdb.

#it allows the programme to:
#pause  program execution
#inspect variables and their values
#step through the code line by line
#p-insert breakpoints to pause execution at specific points
#q-quit the debugger and resume normal execution
#l-list the current line of code and surrounding lines
#n-next line of code
#w-display call stack information
#c-continue execution until the next breakpoint or the end of the program
#b-set a breakpoint at a specific line number or function
#pp-pretty print the value of an expression or variable
#p-print the value of an expression or variable
#u-move up one level in the call stack
#d-move down one level in the call stack

# import pdb

# mark=[80,90,75]
# total=sum(mark)

# pdb.set_trace()
# average=total/len(mark)
# print("average:",average)

#scenario:smart traffic light sumalator imagine you are developing a smart traffic mangement system for busy city the system simulate the traffic system at difrerent road intersection and change clour simulatanoysly for each intersection for two intection n,s north ,south and e,w reprsents east west trafiic direction each direction can have the light red,yellow or green.if n,s is green then e,w is red , and yellow so program should change color simulanously

def switch_traffic_lights(n_s_light, e_w_light):
    if n_s_light == "green":
        e_w_light = "red"
    elif n_s_light == "yellow":
        e_w_light = "red"
    elif n_s_light == "red":
        e_w_light = "green"
    else:
        raise ValueError("Invalid light color for N/S direction")
    
    assert not(n_s_light=="green" and e_w_light=="green"), "SAFETY ERROR: North-South and East-West cannot both be green!"

    return n_s_light, e_w_light

if __name__ == "__main__":
    traffic_cycle=["green","yellow","red","yellow"]
    ew_state="green"

    print("Smart Intersection Traffic Light Simulator")
    for step,ns_status in enumerate(traffic_cycle, start=1):
        ew_status, ns_status = switch_traffic_lights(ns_status, ew_state)
        print(f"Street{step} -> N/S:{ns_status.upper()}, E/W Light: {ew_status.upper()}")









