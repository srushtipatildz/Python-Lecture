# A decorator allows us to add extra functionality to an existing 
#function without modifying its original code..!
#functions passed as arguments:
# def greet():
#     print("hello")
# def demo(func):
#     func()
# demo(greet)   

# decorator:
# def decorator(func):
#     def wrapper():
#         print("start")
#         func()
#         print("end")
#     return wrapper 

# def greet():
#     print("helloo")
# result=decorator(greet)

# result()

# decorator actual function:
# def decorator(func):
#     def wrapper():
#         print("Start")
#         func()
#         print("endd")
#     return wrapper
# @decorator
# def greet():
#     print("hello")
# @decorator
# def welcome():
#     print("welcomeee")
# greet()
# welcome()

# With arguments:
# def decorator(func):
#     def wrapper(name):
#         print("start")
#         func(name)
#         print("end")
#     return wrapper
# @decorator
# def greet(name):
#     print("Helloo,",name)
# greet("srushhhh")

#QCreate a decorator named message_decorator that prints Starting execution
#before the original function and Execution completed after it.
#Apply it to a function named display that prints Welcome to Python

def message_decorator(func):
    def wrapper():
        print("starting execution")
        func()
        print("execution ended")

    return wrapper
@message_decorator
def display():
    print("wlc")
display()

# 
def decorator(func):
    def wrapper():
        print("greeting started")
        func()
    return wrapper
def name(name):
    print("hello",name)
name("srush")

