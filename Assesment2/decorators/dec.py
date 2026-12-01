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