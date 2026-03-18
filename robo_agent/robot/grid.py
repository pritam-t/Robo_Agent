# ──────────────────────────────────────────────────────────────
#  GridWorld — 3 selectable layout patterns
#
#  Usage:
#    from robot.grid import GridWorld
#
#    grid = GridWorld(pattern=1)   # 1, 2, or 3
#    grid.display()
# ──────────────────────────────────────────────────────────────

PATTERNS = {
    1: {
        "name": "Classic",
        "description": "Simple wall — straight path blocked in middle row",
        "grid": [
            ["R", ".", ".", "."],
            ["X", "X", ".", "."],
            [".", ".", ".", "C"],
        ],
        "robot_pos":   [0, 0],
        "charger_pos": [2, 3],
    },
    2: {
        "name": "Maze",
        "description": "L-shaped walls — robot must navigate around two barriers",
        "grid": [
            ["R", ".", ".", "."],
            [".", "X", "X", "."],
            [".", "X", ".", "C"],
        ],
        "robot_pos":   [0, 0],
        "charger_pos": [2, 3],
    },
    3: {
        "name": "Corridor",
        "description": "Narrow corridor — only one safe path through the middle",
        "grid": [
            ["R", "X", ".", "."],
            [".", ".", ".", "X"],
            ["X", "X", ".", "C"],
        ],
        "robot_pos":   [0, 0],
        "charger_pos": [2, 3],
    },
}


def list_patterns():
    """Print all available grid patterns."""
    print("Available grid patterns:")
    print("-" * 40)
    for num, p in PATTERNS.items():
        print(f"  Pattern {num} — {p['name']}")
        print(f"    {p['description']}")
        for row in p["grid"]:
            print(f"    {' '.join(row)}")
        print()


class GridWorld:
    def __init__(self, pattern: int = 1):
        """
        Initialize the grid with a selected pattern.

        Args:
            pattern: 1, 2, or 3. Defaults to 1 (Classic).
        """
        if pattern not in PATTERNS:
            raise ValueError(f"Invalid pattern '{pattern}'. Choose 1, 2, or 3.")

        p = PATTERNS[pattern]
        self.pattern_num  = pattern
        self.pattern_name = p["name"]

        # Deep copy so mutations don't affect the template
        self.grid        = [row[:] for row in p["grid"]]
        self.robot_pos   = list(p["robot_pos"])
        self.charger_pos = list(p["charger_pos"])

        print(f"[GridWorld] Loaded pattern {pattern}: {p['name']} — {p['description']}")

    def display(self):
        print(f"[Pattern {self.pattern_num}: {self.pattern_name}]")
        for row in self.grid:
            print(" ".join(row))
        print()

    def get_state(self) -> str:
        """Return a readable string of the current grid for the AI."""
        return "\n".join(" ".join(row) for row in self.grid)

    def move(self, direction: str) -> bool:
        direction = direction.strip().upper()
        x, y = self.robot_pos

        new_x, new_y = x, y
        if direction == "UP":
            new_x -= 1
        elif direction == "DOWN":
            new_x += 1
        elif direction == "LEFT":
            new_y -= 1
        elif direction == "RIGHT":
            new_y += 1
        else:
            print(f"[GridWorld] Unknown direction: {direction}")
            return False

        # Bounds check
        if not (0 <= new_x < len(self.grid) and 0 <= new_y < len(self.grid[0])):
            print(f"[GridWorld] Move out of bounds: {direction}")
            return False

        # Obstacle check
        if self.grid[new_x][new_y] == "X":
            print(f"[GridWorld] Obstacle in the way! Cannot move {direction}")
            return False

        # Update grid
        self.grid[self.robot_pos[0]][self.robot_pos[1]] = "."
        self.robot_pos = [new_x, new_y]
        if self.is_goal_reached():
            self.grid[new_x][new_y] = "C"  # Keep charger visible on arrival
        else:
            self.grid[new_x][new_y] = "R"

        return True

    def is_goal_reached(self) -> bool:
        return self.robot_pos == self.charger_pos