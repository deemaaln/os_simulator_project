
def get_gantt_chart(segments):
    print("\nGantt Chart:")

    for segment in segments:
        process, start, end = segment
        print(f"| {process} ", end="")

    print("|")

    for segment in segments:
        print(f"{segment[1]:<8}", end="")

    print(segments[-1][2])


def display_results(name, results, segments):
    print("\n================================")
    print(name)
    print("================================")

    print("\nProcess  AT  BT  CT  TAT  WT")

    total_waiting = 0
    total_turnaround = 0

    for p in results:
        print(
            f"{p['id']:<8} "
            f"{p['arrival']:<3} "
            f"{p['burst']:<3} "
            f"{p['completion']:<3} "
            f"{p['turnaround']:<4} "
            f"{p['waiting']}"
        )

        total_waiting += p["waiting"]
        total_turnaround += p["turnaround"]

    count = len(results)

    print("\nAverage Waiting Time:",
          round(total_waiting / count, 2))

    print("Average Turnaround Time:",
          round(total_turnaround / count, 2))

    get_gantt_chart(segments)


def fcfs(processes):
    ordered = sorted(
        processes,
        key=lambda p: (p["arrival"], p["order"])
    )

    time = 0
    results = []
    segments = []

    for p in ordered:
        if time < p["arrival"]:
            segments.append(("IDLE", time, p["arrival"]))
            time = p["arrival"]

        start = time
        time += p["burst"]

        turnaround = time - p["arrival"]
        waiting = turnaround - p["burst"]

        results.append({
            "id": p["id"],
            "arrival": p["arrival"],
            "burst": p["burst"],
            "completion": time,
            "turnaround": turnaround,
            "waiting": waiting
        })

        segments.append((p["id"], start, time))

    return results, segments


def sjf(processes):
    pending = processes.copy()

    time = 0
    results = []
    segments = []

    while pending:

        available = [
            p for p in pending
            if p["arrival"] <= time
        ]

        if not available:
            next_arrival = min(
                p["arrival"] for p in pending
            )

            segments.append(("IDLE", time, next_arrival))
            time = next_arrival
            continue

        # Choose the shortest available process
        selected = min(
            available,
            key=lambda p: (
                p["burst"],
                p["arrival"],
                p["order"]
            )
        )

        start = time
        time += selected["burst"]

        turnaround = time - selected["arrival"]
        waiting = turnaround - selected["burst"]

        results.append({
            "id": selected["id"],
            "arrival": selected["arrival"],
            "burst": selected["burst"],
            "completion": time,
            "turnaround": turnaround,
            "waiting": waiting
        })

        segments.append((selected["id"], start, time))

        pending.remove(selected)

    return results, segments


def run_cpu_scheduling():

    print("\n===== CPU SCHEDULING =====")

    while True:
        try:
            count = int(input("Enter number of processes: "))
            if count > 0:
                break
            print("Enter at least one process.")
        except ValueError:
            print("Please enter a valid integer.")

    processes = []

    for i in range(count):

        print(f"\nProcess P{i + 1}")

        while True:
            try:
                arrival = int(input("Arrival Time: "))
                if arrival >= 0:
                    break
                print("Arrival time cannot be negative.")
            except ValueError:
                print("Enter a valid integer.")

        while True:
            try:
                burst = int(input("Burst Time: "))
                if burst > 0:
                    break
                print("Burst time must be greater than zero.")
            except ValueError:
                print("Enter a valid integer.")

        processes.append({
            "id": f"P{i + 1}",
            "arrival": arrival,
            "burst": burst,
            "order": i
        })

    # Run FCFS
    fcfs_results, fcfs_segments = fcfs(processes)

    display_results(
        "FIRST COME FIRST SERVED (FCFS)",
        fcfs_results,
        fcfs_segments
    )

    # Run SJF
    sjf_results, sjf_segments = sjf(processes)

    display_results(
        "SHORTEST JOB FIRST (SJF)",
        sjf_results,
        sjf_segments
    )

    print("\n===== ALGORITHM COMPARISON =====")

    fcfs_wait = sum(p["waiting"] for p in fcfs_results) / count
    sjf_wait = sum(p["waiting"] for p in sjf_results) / count

    print("FCFS Average Waiting Time:", round(fcfs_wait, 2))
    print("SJF Average Waiting Time:", round(sjf_wait, 2))

    if fcfs_wait < sjf_wait:
        print("FCFS has the lower average waiting time.")
    elif sjf_wait < fcfs_wait:
        print("SJF has the lower average waiting time.")
    else:
        print("Both algorithms have equal average waiting time.")
