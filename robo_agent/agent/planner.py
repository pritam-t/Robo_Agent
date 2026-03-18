from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key)

def plan_path(environment: str, robot_pos: list, goal: str) -> list:
    """
    Ask the AI to plan a full sequence of moves to reach the goal.

    Args:
        environment: Current grid as a string.
        robot_pos: [row, col] of the robot.
        goal: The goal description.

    Returns:
        A list of moves e.g. ["RIGHT", "DOWN", "RIGHT"]
    """
    prompt = f"""You are a robot path planner.

Grid (3 rows x 4 columns):
{environment}

Legend:
- R = Robot (start)
- X = Obstacle (blocked)
- C = Charging Station (goal)
- . = Free cell

Your position: Row {robot_pos[0]}, Column {robot_pos[1]}
Goal: {goal}

Plan the shortest safe path from R to C.
Respond ONLY with a comma-separated list of moves.
Example: RIGHT, DOWN, RIGHT, DOWN

Do not include any explanation. Only the move list.
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    raw = response.choices[0].message.content.strip().upper()

    # Parse the comma-separated moves
    moves = []
    for token in raw.split(","):
        move = token.strip()
        if move in ("UP", "DOWN", "LEFT", "RIGHT"):
            moves.append(move)

    return moves


def bfs_plan(grid: list, start: list, goal: list) -> list:
    """
    Fallback: BFS-based deterministic path planner (no AI needed).

    Args:
        grid: 2D list of the current grid.
        start: [row, col] starting position.
        goal: [row, col] goal position.

    Returns:
        List of moves to reach goal, or empty list if no path.
    """
    from collections import deque

    rows, cols = len(grid), len(grid[0])
    queue = deque()
    queue.append((start[0], start[1], []))
    visited = set()
    visited.add((start[0], start[1]))

    direction_map = {
        "UP": (-1, 0),
        "DOWN": (1, 0),
        "LEFT": (0, -1),
        "RIGHT": (0, 1),
    }

    while queue:
        x, y, path = queue.popleft()

        if [x, y] == goal:
            return path

        for move, (dx, dy) in direction_map.items():
            nx, ny = x + dx, y + dy
            if (
                0 <= nx < rows
                and 0 <= ny < cols
                and (nx, ny) not in visited
                and grid[nx][ny] != "X"
            ):
                visited.add((nx, ny))
                queue.append((nx, ny, path + [move]))

    return []  # No path found