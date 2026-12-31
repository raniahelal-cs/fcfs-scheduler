"""First-Come, First-Served (FCFS) CPU scheduling simulator."""


# Shared helpers from the team project: input, Gantt chart and results table

def read_int(prompt, min_value=None):
    """Read an integer; ask again if the input is not valid."""
    while True:
        text = input(prompt).strip()
        try:
            value = int(text)
        except ValueError:
            print("  Please enter a whole number.")
            continue

        if min_value is not None and value < min_value:
            print(f"  Value must be at least {min_value}.")
            continue

        return value


def get_processes():
    n = read_int("Enter number of processes: ", min_value=1)

    print("(Priority is shown in the table but does not affect FCFS)")

    processes = []
    for i in range(n):
        print(f"\nProcess P{i + 1}")
        at = read_int("  Arrival Time: ", min_value=0)
        bt = read_int("  Burst Time: ", min_value=1)
        pr = read_int("  Priority: ", min_value=0)

        processes.append({
            "pid": f"P{i + 1}",
            "at": at,
            "bt": bt,
            "priority": pr
        })

    return processes


def add_gantt(gantt, pid, start, end):
    """Add a block to the Gantt chart, merging it with the previous
    block if the same process continues running."""
    if gantt and gantt[-1][0] == pid and gantt[-1][2] == start:
        gantt[-1][2] = end
    else:
        gantt.append([pid, start, end])


def print_gantt(gantt):
    """Print the Gantt chart with each time label under its border."""
    if not gantt:
        return

    bar = "|"
    border = "+"
    times = str(gantt[0][1])
    pos = 0  # column of the current block's right border

    for pid, start, end in gantt:
        width = max(len(pid), len(str(end))) + 4
        bar += pid.center(width) + "|"
        border += "-" * width + "+"
        pos += width + 1
        # put the end time under this block's right border
        if len(times) >= pos:
            times += " "
        times = times.ljust(pos) + str(end)

    print(border)
    print(bar)
    print(border)
    print(times)


def display_results(title, processes, completion, gantt):
    """Print the result table, the Gantt chart and the averages."""
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)

    header = f"{'Process':<9}{'AT':>5}{'BT':>5}{'Priority':>10}{'CT':>6}{'TAT':>6}{'WT':>6}"
    print(header)
    print("-" * len(header))

    total_wt = 0
    total_tat = 0

    for p in processes:
        pid = p["pid"]
        tat = completion[pid] - p["at"]   # Turnaround = Completion - Arrival
        wt = tat - p["bt"]                # Waiting = Turnaround - Burst

        total_tat += tat
        total_wt += wt

        print(f"{pid:<9}{p['at']:>5}{p['bt']:>5}{p['priority']:>10}"
              f"{completion[pid]:>6}{tat:>6}{wt:>6}")

    print("\nGantt Chart:")
    print_gantt(gantt)

    n = len(processes)
    avg_wt = total_wt / n
    avg_tat = total_tat / n

    print(f"\nAverage Waiting Time:    {avg_wt:.2f}")
    print(f"Average Turnaround Time: {avg_tat:.2f}")


# FCFS algorithm

def FCFS_Scheduling(processes):
    """First-Come, First-Served: run processes in order of arrival."""
    ordered = sorted(processes, key=lambda p: p["at"])

    time = 0
    gantt = []
    completion = {}

    for p in ordered:
        if time < p["at"]:
            add_gantt(gantt, "Idle", time, p["at"])
            time = p["at"]

        start = time
        time += p["bt"]

        add_gantt(gantt, p["pid"], start, time)
        completion[p["pid"]] = time

    display_results("FCFS Scheduling Results",
                           processes, completion, gantt)


if __name__ == "__main__":
    FCFS_Scheduling(get_processes())
