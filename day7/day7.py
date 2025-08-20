import threading
import time

# def my_task():
#     print("Task is running inside a thread")

# #create thred object
# t1 = threading.Thread(target=my_task)#
# #start 
# t1.start()

# #join
# t1.join()

def print_num():
               for i in range(1,6):
                       print("NUmber:",i)
                       time.sleep(1)
def print_letters():
        for letter in ("A","B","C","D","E"):
                print("Letter:",letter)
                time.sleep(1)

#creating threads
t1= threading.Thread(target=print_letters)
t2= threading.Thread(target=print_num)

#strating threads
t1.start()
t2.start()

#wait 
t1.join()
t2.join()

print("Both threads completed...")





