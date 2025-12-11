import threading   # Import threading module to create and manage threads
import time        # Import time module to use sleep() for simulating work

# Create two locks (used to control access to shared resources)
resource_1 = threading.Lock()  
resource_2 = threading.Lock()

# Function for the first thread
def thread_1():
    with resource_1:  # Acquire resource_1 lock (blocks other threads from using it)
        print("thread 1 acquire res 1")  # Confirm resource 1 is acquired
        time.sleep(1)  # Simulate some work while holding the lock
        print("thread 1 waiting for resource 2")  # About to try acquiring resource 2
    with resource_2:  # Acquire resource_2 lock
        print("thread 1 acquire res 2")  # Confirm resource 2 is acquired

# Function for the second thread
def thread_2():
    with resource_2:  # Acquire resource_2 lock
        print("thread 2 acquire res 2")  # Confirm resource 2 is acquired
        time.sleep(1)  # Simulate some work while holding the lock
        print("thread 2 waiting for resource 1")  # About to try acquiring resource 1
    with resource_1:  # Acquire resource_1 lock
        print("thread 2 acquire res 1")  # Confirm resource 1 is acquired

# Create two thread objects assigned to the functions
a = threading.Thread(target=thread_1)
b = threading.Thread(target=thread_2)

# Start both threads
a.start()
b.start()

# Note: This code can lead to a deadlock because:
# thread_1 holds resource_1 and waits for resource_2
# thread_2 holds resource_2 and waits for resource_1
# They could end up waiting forever.
