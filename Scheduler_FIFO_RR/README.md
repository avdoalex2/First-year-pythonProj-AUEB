# README - Process Scheduler Simulator (sim-schedule.py)

---

## Description

- The user provides a file containing processes and their execution times.
- The program creates a list of tuples containing the process name and its execution time.

---

## Scheduling Techniques

The program implements 2 techniques:

- **First Come First Serve** - Processes are executed in the order they arrive
- **Round Robin** - Processes are executed in 2-second intervals, meaning each process is given a 2 sec time slot

---

## For each of the 2 techniques (First Come First Serve, Round Robin):

- The program calculates the total execution time of the processes
- The program calculates the average waiting time of the processes
	(Both results are displayed on screen)
- The program creates a schedule containing the process name and the time at which it is executed

---

## Output Files

The program creates 2 files (`schedule_rr.txt`, `schedule_fcfs.txt`):

- Each file contains every time slot and the name of the process being executed at that time
- `schedule_rr.txt` is created based on the Round Robin technique
- `schedule_fcfs.txt` is created based on the First Come First Serve technique
