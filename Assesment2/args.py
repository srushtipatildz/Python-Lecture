import threading
# normal execution:
def display_std(name,roll_no):
    print("Name",name)
    print("roll_no",roll_no)
# display_std("srushh",70)

# using threads:
t1=threading.Thread(target=display_std,args=("Srushtiii",100))
t1.start()