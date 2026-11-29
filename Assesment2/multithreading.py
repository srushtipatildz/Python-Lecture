import threading
import time
def display1():
    for i in range(3):
        print("First Thread")
        time.sleep(2)
def display2():
    for i in range(3):
        print("Second Thread")
t1=threading.Thread(target=display1)
t2=threading.Thread(target=display2)
t1.start()
t1.join()
t2.start()

