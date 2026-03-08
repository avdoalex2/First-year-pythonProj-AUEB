# README - Robot Grid Search

## Description

- The world is read from a file chosen by the user:
	- File with 10 rows and 10 columns ( 10 x 10 )
	- Each element of the file contains one of 3 specific values: `.`, `#`, `*`
	- If a file that does not meet the above 2 conditions is given, an error message is displayed

- The user is given 3 possible options:
	- 2 Strategy options:
		- BFS (Breadth-First Search)
		- SWEEP
	- 1 option to terminate the program:
		- END

---

## Robot Movement Strategies

The robot starts from position (0,0)

- **BFS:** The shortest path is created for the robot to follow, in order to collect the nearest object while avoiding obstacles (if one exists).

- **SWEEP:** The robot moves from right to left, collecting any object it encounters. If the robot has an obstacle in front of it, the robot "flies" over it using its built-in Helicopter system.

---

## Movement Notes

- When the robot collects an object in the world, the value `#` will be replaced with `.`

- The robot's movement stops if there are no more objects (`#`) in the world

or

- When the robot has made 80 steps

---

## Program Output

The program displays the initial and final state of the world, and the world as the robot moves. The user chooses the frequency at which the world is displayed as the robot moves.

- **While the robot moves:**
	- The row and column of the robot are displayed if it collects an object

- **At the end:**
	- The total objects collected by the robot, the steps taken, and the reason for termination are displayed
