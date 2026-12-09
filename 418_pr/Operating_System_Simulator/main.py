from page_replacement import run_page_replacement
from memory_allocation import run_memory_allocation
from bankers_algorithm import run_bankers_algorithm
from synchronization import run_synchronization_demo
from process_management import run_process_demo
from cpu_scheduling import run_cpu_scheduling


def main():

    while True:

        print("\n================================")
        print("     OPERATING SYSTEM SIMULATOR")
        print("================================")

        print("1. Process Management")
        print("2. CPU Scheduling")
        print("3. Multithreading and Synchronization")
        print("4. Banker's Algorithm")
        print("5. Memory Allocation")
        print("6. Page Replacement")
        print("7. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            run_process_demo()

        elif choice == "2":
            run_cpu_scheduling()

        elif choice == "3":
             run_synchronization_demo()
        elif choice == "4":
            run_bankers_algorithm()

        elif choice == "5":
            run_memory_allocation()

        elif choice == "6":
            run_page_replacement()

        elif choice == "7":
            print("Exiting Operating System Simulator.")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()

from cpu_scheduling import run_cpu_scheduling

