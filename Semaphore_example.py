import threading   # Import threading module to create and manage threads
import time        # Import time module to use sleep() for simulating work
#
# Create a semaphore with 1 permit (like 1 doctor / 1 resource)
# Only 1 patient can enter the examination room at a time
receptionect = threading.Semaphore(1)

# Function for each patient
def enter_examinationroom(n):
    print(f"Patient {n} is waiting for his turn")  # Patient arrives and waits
    receptionect.acquire()  # Acquire the semaphore (enter examination room)
    print(f"Patient {n} is in the examination room")  # Patient enters
    time.sleep(2)  # Simulate time spent with the doctor
    receptionect.release()  # Release semaphore (leave examination room)
    print(f"Patient {n} is out of the examination room")  # Patient leaves

# Create 10 patient threads
patients = []
for i in range(10):
    patient = threading.Thread(target=enter_examinationroom, args=(i,))
    patients.append(patient)

# Start all patient threads
for patient in patients:
    patient.start()
