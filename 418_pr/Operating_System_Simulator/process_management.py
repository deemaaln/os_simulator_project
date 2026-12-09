
import os
import multiprocessing
import time


def child_process():
    print("\n--- CHILD PROCESS ---")
    print("Child Process ID:", os.getpid())
    print("Parent Process ID:", os.getppid())

    print("Child process is working...")
    time.sleep(2)

    print("Child process has finished!")


def run_process_demo():
    print("\n===== PROCESS MANAGEMENT =====")

    print("Parent Process ID:", os.getpid())

    # Create the child process
    child = multiprocessing.Process(target=child_process)

    # Start the child process
    child.start()

    print("Child Process ID:", child.pid)
    print("\nParent is waiting for the child...")

    # Parent waits until child finishes
    child.join()

    print("\nChild process has completed.")
    print("Child exit code:", child.exitcode)
    print("Parent process continues.")
