# Water Jug Problem Using BFS

## About the Project

This project solves the Water Jug Problem using Python and the Breadth-First Search (BFS) algorithm.

It uses two jugs with capacities of 4 litres and 3 litres. The goal is to measure exactly 2 litres of water in either jug.

## Technologies Used
- Python
- Breadth-First Search (BFS)
- Queue
- Set and Dictionary

## How It Works

The program starts with both jugs empty. It generates possible operations such as filling, emptying, and pouring water between the jugs.

BFS explores the possible states level by level and finds a solution. A visited set prevents the same state from being explored repeatedly.

## How to Run

1. Install Python.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run:

```bash
python water-jug-problem.py
```

## Result

The program successfully finds a solution where Jug B contains exactly 2 litres of water.

The solution is displayed as a sequence of states and operations.

## Learning Outcome

Through this project, I learned about state-space representation, state transitions, queues, visited states, and the BFS search algorithm.