import time

start_time = time.time()
duration = 5 * 60  # 5 minutes in seconds

while time.time() - start_time < duration:
    print("Service two: Sleeping for 5 seconds...")
    time.sleep(5)

print("Finished running service two for 5 minutes.")
