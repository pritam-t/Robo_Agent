from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key)

def get_next_action(environment: str, robot_pos: list, goal: str, memory_context: str = "") -> str:
    """
    Ask the AI brain to decide the next move.

    Args:
        environment: Current grid as a string.
        robot_pos: [row, col] of the robot.
        goal: The goal description.
        memory_context: Past experiences from memory (optional).

    Returns:
        One of: UP, DOWN, LEFT, RIGHT
    """
    memory_section = f"\nPast memory:\n{memory_context}" if memory_context else ""

    prompt = f"""You are an intelligent robot navigation AI.

Your goal: {goal}

Grid Legend:
- R = Robot (your current position)
- X = Obstacle (cannot move here)
- C = Charging Station (your target)
- . = Empty cell (safe to move)

Current Grid:
{environment}

Your current position: Row {robot_pos[0]}, Column {robot_pos[1]}
{memory_section}

Rules:
1. Never move into an X (obstacle).
2. Never move outside the grid boundaries (3 rows x 4 columns).
3. Try to reach C (charging station) efficiently.
4. Think step-by-step before choosing.

Respond with ONLY one word — your next move:
UP, DOWN, LEFT, or RIGHT
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    action = response.choices[0].message.content.strip().upper()

    # Sanitize — extract only valid direction if AI returns extra text
    for word in action.split():
        if word in ("UP", "DOWN", "LEFT", "RIGHT"):
            return word

    return action  # fallback: return raw response