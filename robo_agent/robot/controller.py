from agent.brain import get_next_action
from agent.reasoning import reason_about_environment
from agent.planner import plan_path, bfs_plan
from memory.qdrant_store import search_memory, store_memory, get_recent_memories

class RobotController:
    """
    Orchestrates all agent components:
    - Reasoning: understand the situation
    - Planning: decide a sequence of moves
    - Brain: get next action (AI-driven)
    - Memory: store and retrieve experiences
    """

    def __init__(self, grid_world, goal: str, use_planner: bool = True):
        self.grid = grid_world
        self.goal = goal
        self.use_planner = use_planner
        self.planned_moves = []
        self.step_count = 0

    def observe(self) -> str:
        """Get current grid state as string."""
        return self.grid.get_state()

    def think(self) -> str:
        """Run reasoning module to understand current situation."""
        env = self.observe()
        reasoning = reason_about_environment(env, self.grid.robot_pos, self.goal)
        print(f"[Reasoning] {reasoning}\n")
        store_memory(f"Step {self.step_count} reasoning: {reasoning}")
        return reasoning

    def plan(self) -> list:
        """Use BFS planner to get full path (reliable fallback)."""
        path = bfs_plan(self.grid.grid, self.grid.robot_pos, self.grid.charger_pos)
        print(f"[Planner] Planned path: {path}")
        return path

    def act(self) -> str:
        """
        Decide and execute the next action.
        Uses pre-planned moves if available, otherwise asks AI brain.
        """
        env = self.observe()
        memory_context = get_recent_memories(n=3)

        # Retrieve relevant past experiences based on current position
        relevant = search_memory(f"position {self.grid.robot_pos}")
        if relevant:
            memory_context += "\nRelevant past experience:\n" + "\n".join(relevant)

        if self.planned_moves:
            action = self.planned_moves.pop(0)
            print(f"[Controller] Using planned move: {action}")
        else:
            action = get_next_action(env, self.grid.robot_pos, self.goal, memory_context)
            print(f"[Controller] AI decided: {action}")

        success = self.grid.move(action)

        # Store action in memory
        status = "success" if success else "blocked"
        store_memory(f"Step {self.step_count}: moved {action} -> {status} | pos={self.grid.robot_pos}")

        self.step_count += 1
        return action

    def run(self, max_steps: int = 15):
        """
        Main agent loop: observe → think → plan → act → repeat.
        """
        print("=" * 40)
        print(f"RoboAgent Starting | Goal: {self.goal}")
        print("=" * 40)

        # Initial plan using BFS
        if self.use_planner:
            self.planned_moves = self.plan()

        for step in range(max_steps):
            print(f"\n--- Step {step + 1} ---")
            self.grid.display()

            if self.grid.is_goal_reached():
                print("✅ Goal Reached! Robot has reached the charging station.")
                break

            # Re-plan if planned moves exhausted
            if self.use_planner and not self.planned_moves:
                print("[Controller] Re-planning...")
                self.planned_moves = self.plan()

            # Think (optional reasoning log — comment out to skip AI reasoning call)
            # self.think()

            # Act
            action = self.act()
            print(f"[Grid] Robot position after move: {self.grid.robot_pos}")

        else:
            print("\n⚠️  Max steps reached without finding goal.")

        print("\nFinal Grid:")
        self.grid.display()