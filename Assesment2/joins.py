# 7. Three threads: Create three functions 
# named download_file, send_email, and generate_report.
# Simulate each task using sleep() with different durations.
#  Run all three using threads and wait for all of them using join().
import threading
import time
def download_file():
    time.sleep(3)
    print("File is downloaded")
def send_email():
    time.sleep(1)
    print("email sent")
def generate_report():
    time.sleep(2)
    print("report generated")
t1=threading.Thread(target=download_file)
t2=threading.Thread(target=send_email)
t3=threading.Thread(target=generate_report)


t1.start()
t1.join()

t2.start()
t2.join()

t3.start()
t3.join()
