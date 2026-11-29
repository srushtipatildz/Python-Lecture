import threading
import time
def display1():
    time.sleep(2)
    print("thread 1 started")
def display2():
    print("thread 2 started")
start=time.time()
t1=threading.Thread(target=display1)
t2=threading.Thread(target=display2)
t1.start()
t1.join()
t2.start()
t2.join()
end=time.time()
print("Time taken:",end-start)