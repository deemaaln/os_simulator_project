
def memory_allocation(blocks, processes, method):

    # Create a separate copy of available memory
    remaining = blocks.copy()

    allocations = []
    unallocated = []

    # Process each process one by one
    for process_id, process_size in processes:

        suitable_blocks = []

        # Find blocks that have enough free memory
        for i in range(len(remaining)):

            if remaining[i] >= process_size:
                suitable_blocks.append(i)

        # No suitable block found
        if not suitable_blocks:
            allocations.append(
                (process_id, process_size, "Not Allocated")
            )
            unallocated.append(process_id)
            continue

        # Select a block according to the algorithm
        if method == "First Fit":

            selected = suitable_blocks[0]

        elif method == "Best Fit":

            selected = min(
                suitable_blocks,
                key=lambda i: remaining[i]
            )

        elif method == "Worst Fit":

            selected = max(
                suitable_blocks,
                key=lambda i: remaining[i]
            )

        # Allocate memory
        remaining[selected] -= process_size

        allocations.append(
            (process_id, process_size, f"B{selected + 1}")
        )

    # Display results
    print("\n================================")
    print(method.upper())
    print("================================")

    print("\nProcess\tSize\tBlock")

    for process_id, size, block in allocations:

        print(f"{process_id}\t{size}\t{block}")

    # Calculate free memory
    total_memory = sum(blocks)
    free_memory = sum(remaining)
    allocated_memory = total_memory - free_memory

    utilization = (allocated_memory / total_memory) * 100

    print("\nRemaining Memory in Each Block:")

    for i in range(len(remaining)):
        print(f"B{i + 1}: {remaining[i]} KB")

    print("\nTotal Memory:", total_memory, "KB")
    print("Allocated Memory:", allocated_memory, "KB")
    print("Remaining Free Memory:", free_memory, "KB")

    print("Memory Utilization:", round(utilization, 2), "%")

    print("Number of Unallocated Processes:", len(unallocated))

    if unallocated:
        print("Unallocated Processes:", ", ".join(unallocated))
    else:
        print("All processes were allocated successfully.")

    print("Remaining free-space blocks:", 
          sum(1 for size in remaining if size > 0))

    return {
        "utilization": utilization,
        "free_memory": free_memory,
        "unallocated": unallocated,
        "remaining": remaining
    }


def run_memory_allocation():

    print("\n===== MEMORY ALLOCATION =====")

    # Input number of memory blocks
    while True:
        try:
            block_count = int(input("Enter number of memory blocks: "))
            if block_count > 0:
                break
            print("Enter at least one block.")
        except ValueError:
            print("Enter a valid integer.")

    blocks = []

    for i in range(block_count):

        while True:
            try:
                size = int(input(f"Enter size of Block B{i + 1} (KB): "))

                if size > 0:
                    blocks.append(size)
                    break

                print("Block size must be positive.")

            except ValueError:
                print("Enter a valid integer.")

    # Input number of processes
    while True:
        try:
            process_count = int(input("\nEnter number of processes: "))

            if process_count > 0:
                break

            print("Enter at least one process.")

        except ValueError:
            print("Enter a valid integer.")

    processes = []

    for i in range(process_count):

        while True:
            try:
                size = int(input(f"Enter size of P{i + 1} (KB): "))

                if size > 0:
                    processes.append((f"P{i + 1}", size))
                    break

                print("Process size must be positive.")

            except ValueError:
                print("Enter a valid integer.")

    # Run all three algorithms independently
    first_fit = memory_allocation(
        blocks, processes, "First Fit"
    )

    best_fit = memory_allocation(
        blocks, processes, "Best Fit"
    )

    worst_fit = memory_allocation(
        blocks, processes, "Worst Fit"
    )

    # Compare the algorithms
    print("\n===== ALGORITHM COMPARISON =====")

    print("\nAlgorithm\tUtilization\tFree Memory")

    results = [
        ("First Fit", first_fit),
        ("Best Fit", best_fit),
        ("Worst Fit", worst_fit)
    ]

    for name, result in results:

        print(
            f"{name}\t"
            f"{result['utilization']:.2f}%\t\t"
            f"{result['free_memory']} KB"
        )

    print("\nFragmentation Evaluation:")
    print("First Fit: Uses the first suitable available block.")
    print("Best Fit: Attempts to reduce leftover space per allocation.")
    print("Worst Fit: Uses the largest suitable available block.")
    print("All three may leave unused free memory.")
