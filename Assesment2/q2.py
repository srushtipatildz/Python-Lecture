import time
def display1():
 print("function 1 started")
 time.sleep(2)
 print("function 1 ended")

def display2():
 print("function 2 started")
 time.sleep(2)
 print("function 2 ended")

start=time.time()
display1()
display2()
end=time.time()

print("Time:",end-start)