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
def decorator(func):
    def wrapper():
        print("Start")
        func()
        print("endd")
    return wrapper
@decorator
def greet():
    print("hello")
@decorator
def welcome():
    print("welcomeee")
greet()
welcome()