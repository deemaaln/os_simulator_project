
def display_page_table(name, reference_string, frame_count, algorithm):

    frames = [None] * frame_count
    page_faults = 0
    page_hits = 0
    history = []

    # FIFO pointer
    fifo_pointer = 0

    # Track when pages were last used
    last_used = {}

    print("\n================================")
    print(name.upper())
    print("================================")

    print("\nPage\tFrames\t\tResult")

    for i, page in enumerate(reference_string):

        # Check if page is already in memory
        if page in frames:

            page_hits += 1
            result = "HIT"

        else:

            page_faults += 1
            result = "FAULT"

            # FIFO
            if algorithm == "FIFO":

                frames[fifo_pointer] = page

                fifo_pointer = (
                    fifo_pointer + 1
                ) % frame_count

            # LRU
            elif algorithm == "LRU":

                if None in frames:

                    empty_index = frames.index(None)
                    frames[empty_index] = page

                else:

                    # Find the least recently used page
                    oldest_page = min(
                        frames,
                        key=lambda p: last_used[p]
                    )

                    replace_index = frames.index(oldest_page)
                    frames[replace_index] = page

            # Optimal
            elif algorithm == "Optimal":

                if None in frames:

                    empty_index = frames.index(None)
                    frames[empty_index] = page

                else:

                    future_pages = reference_string[i + 1:]

                    future_positions = []

                    for frame_page in frames:

                        if frame_page in future_pages:
                            next_use = future_pages.index(frame_page)
                        else:
                            next_use = float("inf")

                        future_positions.append(next_use)

                    # Replace the page used farthest in the future
                    replace_index = future_positions.index(
                        max(future_positions)
                    )

                    frames[replace_index] = page

        # Update last used time
        last_used[page] = i

        # Save frame contents
        history.append(frames.copy())

        print(
            f"{page}\t{frames}\t\t{result}"
        )

    print("\nTotal Page Hits:", page_hits)
    print("Total Page Faults:", page_faults)

    return {
        "hits": page_hits,
        "faults": page_faults
    }


def run_page_replacement():

    print("\n===== PAGE REPLACEMENT =====")

    # Input reference string
    while True:

        try:
            reference_string = list(map(
                int,
                input(
                    "Enter page reference string (separated by spaces): "
                ).split()
            ))

            if not reference_string:
                print("Please enter at least one page.")
                continue

            if any(page < 0 for page in reference_string):
                print("Page numbers cannot be negative.")
                continue

            break

        except ValueError:
            print("Enter valid numbers separated by spaces.")

    # Input number of frames
    while True:

        try:
            frame_count = int(input("Enter number of frames: "))

            if frame_count > 0:
                break

            print("Frame count must be greater than zero.")

        except ValueError:
            print("Enter a valid integer.")

    # Run FIFO
    fifo_result = display_page_table(
        "FIFO",
        reference_string,
        frame_count,
        "FIFO"
    )

    # Run LRU
    lru_result = display_page_table(
        "LRU",
        reference_string,
        frame_count,
        "LRU"
    )

    # Run Optimal
    optimal_result = display_page_table(
        "Optimal",
        reference_string,
        frame_count,
        "Optimal"
    )

    # Compare results
    print("\n===== ALGORITHM COMPARISON =====")

    print("\nAlgorithm\tHits\tFaults")

    results = [
        ("FIFO", fifo_result),
        ("LRU", lru_result),
        ("Optimal", optimal_result)
    ]

    for name, result in results:

        print(
            f"{name}\t\t"
            f"{result['hits']}\t"
            f"{result['faults']}"
        )

    best_algorithm = min(
        results,
        key=lambda item: item[1]["faults"]
    )

    print(
        "\nLowest Page Faults:",
        best_algorithm[0]
    )
