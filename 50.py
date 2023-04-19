import threading 
import time

def func(seconds):
    print(f"The Sleep Time was set as {seconds}")
    time.sleep(seconds)


# Normal Code:
# func(4)
# func(2)
# func(1)

# Code using Threads
time1 = time.perf_counter()
t1 = threading.Thread(target=func , args=[4])
t2 = threading.Thread(target=func , args=[2])
t3 = threading.Thread(target=func , args=[1])
t1.start()
t2.start()
t3.start()
time2 = time.perf_counter()
print(time2-time1)