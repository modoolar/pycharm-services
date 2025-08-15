import time

start_time = time.time()
duration = 5 * 60  # 5 minutes in seconds

while time.time() - start_time < duration:
    print("Service one: Sleeping for 5 seconds...")
    time.sleep(5)

print("Finished running service one for 5 minutes.")
