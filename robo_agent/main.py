from robot.grid import GridWorld, list_patterns
from robot.controller import RobotController
from memory.qdrant_store import clear_memory

if __name__ == "__main__":

    # ── Pattern selection ──────────────────────────────────────
    list_patterns()

    while True:
        try:
            choice = int(input("Select grid pattern (1 / 2 / 3): ").strip())
            if choice in (1, 2, 3):
                break
            print("  Please enter 1, 2, or 3.")
        except ValueError:
            print("  Please enter a number.")

    # ── Optional: clear memory for a fresh run ─────────────────
    # clear_memory()

    goal = "Reach the charging station (C) while avoiding obstacles (X)"
    grid = GridWorld(pattern=choice)
    agent = RobotController(grid_world=grid, goal=goal, use_planner=True)
    agent.run(max_steps=20)