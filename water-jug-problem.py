
from collections import deque

CAP_A = 4
CAP_B = 3
TARGET = 2


def get_next_states(state):
    a, b = state
    states = []

    states.append(((CAP_A, b), "Fill Jug A"))
    states.append(((a, CAP_B), "Fill Jug B"))
    states.append(((0, b), "Empty Jug A"))
    states.append(((a, 0), "Empty Jug B"))

    transfer = min(a, CAP_B - b)
    states.append(((a - transfer, b + transfer), "Pour A into B"))

    transfer = min(b, CAP_A - a)
    states.append(((a + transfer, b - transfer), "Pour B into A"))

    return states


def is_goal(state):
    a, b = state
    return a == TARGET or b == TARGET


def solve_water_jug():
    initial_state = (0, 0)

    queue = deque([initial_state])
    visited = {initial_state}
    parent = {initial_state: (None, "Start")}

    goal_state = None

    while queue:
        current = queue.popleft()

        if is_goal(current):
            goal_state = current
            break

        for next_state, operation in get_next_states(current):
            if next_state not in visited:
                visited.add(next_state)
                parent[next_state] = (current, operation)
                queue.append(next_state)

    if goal_state is None:
        print("No solution found!")
        return

    path = []
    current = goal_state

    while current is not None:
        previous, operation = parent[current]
        path.append((current, operation))
        current = previous

    path.reverse()

    print("\nWater Jug Problem - BFS Solution")
    print("--------------------------------")

    for step, (state, operation) in enumerate(path):
        print(f"Step {step}: {state} - {operation}")

    print("\nGoal Reached:", goal_state)
    print("Total operations:", len(path) - 1)


if __name__ == "__main__":
    solve_water_jug()

