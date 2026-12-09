
import threading
import time

# Shared counter
counter = 0

# Lock for synchronization
lock = threading.Lock()

# Number of increments per thread
ITERATIONS = 5000


# Function without synchronization
def increment_without_lock():

    global counter

    for i in range(ITERATIONS):

        # Read the current value
        current = counter

        # Allow another thread to run
        time.sleep(0)

        # Update the counter
        counter = current + 1


# Function with synchronization
def increment_with_lock():

    global counter

    for i in range(ITERATIONS):

        # Only one thread can enter this section
        with lock:

            current = counter
            time.sleep(0)
            counter = current + 1


def run_synchronization_demo():

    global counter

    print("\n===== MULTITHREADING AND SYNCHRONIZATION =====")

    # PART 1: Without Lock
    counter = 0

    print("\n--- WITHOUT SYNCHRONIZATION ---")

    thread1 = threading.Thread(
        target=increment_without_lock
    )

    thread2 = threading.Thread(
        target=increment_without_lock
    )

    thread1.start()
    thread2.start()

    thread1.join()
    thread2.join()

    print("Expected Counter:", ITERATIONS * 2)
    print("Actual Counter:", counter)
    print("Race Condition:", counter != ITERATIONS * 2)

    # PART 2: With Lock
    counter = 0

    print("\n--- WITH SYNCHRONIZATION ---")

    thread1 = threading.Thread(
        target=increment_with_lock
    )

    thread2 = threading.Thread(
        target=increment_with_lock
    )

    thread1.start()
    thread2.start()

    thread1.join()
    thread2.join()

    print("Expected Counter:", ITERATIONS * 2)
    print("Actual Counter:", counter)
    print("Race Condition Prevented:", counter == ITERATIONS * 2)
