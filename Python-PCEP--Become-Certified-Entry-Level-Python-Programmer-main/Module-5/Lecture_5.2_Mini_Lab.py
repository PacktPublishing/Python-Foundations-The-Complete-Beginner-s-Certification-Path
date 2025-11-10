# Create a countdown times using while loop
import time

counter = 10

while counter >= 0:
    print ('Countdown: ', counter)

    time.sleep(1)
    counter -= 1

print ('Time is up')