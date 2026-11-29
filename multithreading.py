import threading
import time 
def square(num):
    print(f'square:{num**num}')
    time.sleep(1)
def cube(num):
    print(f"Cube:{num*num*num}")
    time.sleep(2)


