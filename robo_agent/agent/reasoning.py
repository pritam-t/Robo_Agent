from openai import OpenAI

import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key)

def reason_about_environment(environment: str, robot_pos: list, goal: str) -> str:
    """
    Ask the AI to reason about the environment before deciding.
    Returns a short reasoning summary that can be stored in memory or shown as log.

    Args:
        environment: Current grid as a string.
        robot_pos: [row, col] of the robot.
        goal: The goal description.

    Returns:
        A short reasoning string.
    """
    prompt = f"""You are an intelligent robot reasoning system.

Grid:
{environment}

Your position: Row {robot_pos[0]}, Column {robot_pos[1]}
Goal: {goal}

Briefly analyze (2-3 sentences):
1. Where obstacles are relative to you.
2. What the best direction to the goal is.
3. Any risks to avoid.

Be concise. This is for internal logging only.
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content.strip()