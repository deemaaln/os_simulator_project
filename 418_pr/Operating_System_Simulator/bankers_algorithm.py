
def run_bankers_algorithm():

    print("\n===== BANKER'S ALGORITHM =====")

    # Get number of processes
    while True:
        try:
            n = int(input("Enter number of processes: "))
            if n > 0:
                break
            print("Enter at least one process.")
        except ValueError:
            print("Please enter a valid number.")

    # Get number of resource types
    while True:
        try:
            m = int(input("Enter number of resource types: "))
            if m > 0:
                break
            print("Enter at least one resource type.")
        except ValueError:
            print("Please enter a valid number.")

    # Input Allocation Matrix
    print("\nEnter Allocation Matrix:")

    allocation = []

    for i in range(n):
        while True:
            try:
                row = list(map(int, input(
                    f"Allocation for P{i} (enter {m} values): "
                ).split()))

                if len(row) != m or any(x < 0 for x in row):
                    print("Enter exactly", m, "non-negative values.")
                    continue

                allocation.append(row)
                break

            except ValueError:
                print("Enter numbers separated by spaces.")

    # Input Maximum Matrix
    print("\nEnter Maximum Matrix:")

    maximum = []

    for i in range(n):
        while True:
            try:
                row = list(map(int, input(
                    f"Maximum for P{i} (enter {m} values): "
                ).split()))

                if len(row) != m or any(x < 0 for x in row):
                    print("Enter exactly", m, "non-negative values.")
                    continue

                if any(row[j] < allocation[i][j] for j in range(m)):
                    print("Maximum cannot be less than Allocation.")
                    continue

                maximum.append(row)
                break

            except ValueError:
                print("Enter numbers separated by spaces.")

    # Input Available Resources
    while True:
        try:
            available = list(map(int, input(
                "\nEnter Available resources: "
            ).split()))

            if len(available) != m or any(x < 0 for x in available):
                print("Enter exactly", m, "non-negative values.")
                continue

            break

        except ValueError:
            print("Enter numbers separated by spaces.")

    # Calculate Need Matrix
    need = []

    for i in range(n):
        row = []

        for j in range(m):
            row.append(maximum[i][j] - allocation[i][j])

        need.append(row)

    # Display Need Matrix
    print("\n===== NEED MATRIX =====")

    for i in range(n):
        print(f"P{i}: {need[i]}")

    # Banker's Safety Algorithm
    work = available.copy()
    finish = [False] * n
    safe_sequence = []

    while len(safe_sequence) < n:

        found = False

        for i in range(n):

            if not finish[i]:

                can_finish = True

                for j in range(m):
                    if need[i][j] > work[j]:
                        can_finish = False
                        break

                if can_finish:

                    # Release allocated resources
                    for j in range(m):
                        work[j] += allocation[i][j]

                    finish[i] = True
                    safe_sequence.append(f"P{i}")
                    found = True

        if not found:
            break

    # Display Result
    print("\n===== SAFETY RESULT =====")

    if len(safe_sequence) == n:

        print("System is in a SAFE state.")

        print("Safe Sequence:")
        print(" -> ".join(safe_sequence))

    else:

        print("System is in an UNSAFE state.")
        print("No safe sequence exists.")

        unfinished = [
            f"P{i}" for i in range(n) if not finish[i]
        ]

        print("Processes unable to finish:", unfinished)
