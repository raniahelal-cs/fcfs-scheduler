# FCFS CPU Scheduling Simulator

A Python command-line program that simulates First-Come, First-Served (FCFS) CPU scheduling. Processes run in the order they arrive.

## What it does

- Calculates completion, turnaround and waiting time for each process
- Shows the average waiting and turnaround times
- Draws a text Gantt chart, including the time when the CPU is idle

## How to run

You need Python 3. There is nothing else to install.

```bash
python3 fcfs_scheduler.py
```

Enter the number of processes, then the arrival time, burst time and priority of each one. Priority appears in the table but does not affect FCFS.

## Example

```text
FCFS Scheduling Results
============================================================
Process     AT   BT  Priority    CT   TAT    WT
-----------------------------------------------
P1           0    5         3     5     5     0
P2           1    3         1     8     7     4
P3           2    8         4    16    14     6
P4           3    6         2    22    19    13
P5           4    2         5    24    20    18

Gantt Chart:
+------+------+------+------+------+
|  P1  |  P2  |  P3  |  P4  |  P5  |
+------+------+------+------+------+
0      5      8      16     22     24

Average Waiting Time:    8.20
Average Turnaround Time: 13.00
```

P5 needs only 2 time units, but it waits 18 because longer processes arrived first. This is called the convoy effect.

## My contribution

This comes from a team project for the Operating Systems course at Taif University. I wrote the FCFS algorithm (`FCFS_Scheduling`) and the project report. The input, Gantt chart and results table functions are shared code from the team project.
