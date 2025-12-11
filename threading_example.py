import threading   # Imports the threading module so we can create and manage threads
import time        # Imports time so we can use sleep() to pause execution

# This function will be run by the first thread
def print_1():
    print("Start of thread ", threading.current_thread().name)  # Shows which thread started
    time.sleep(2)  # Pauses the thread for 2 seconds (simulates work)
    print("End of thread ", threading.current_thread().name)    # Shows which thread finished

# This function will be run by the second thread
def print_2():
    print("Start of thread ", threading.current_thread().name)  # Shows which thread started
    time.sleep(2)  # Pauses for 2 seconds
    print("End of thread ", threading.current_thread().name)    # Shows which thread finished
    
# Create two thread objects, each assigned to one of the functions above
# 'name' helps identify the thread when printing
a = threading.Thread(target=print_1 , name="Thread 1")
b = threading.Thread(target=print_2 , name="Thread 2")

# Start running both threads at the same time
a.start()
b.start()

