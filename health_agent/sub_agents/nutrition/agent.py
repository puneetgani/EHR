"""
Nutrition agent for providing dietary advice and meal planning.
"""

import os
from google.adk.agents import Agent
from .prompts import return_instructions_nutrition

# Define the nutrition agent
root_agent = Agent(
    model=os.getenv("NUTRITION_AGENT_MODEL", "gemini-2.0-flash"),  # Default to Gemini 2.0 Flash if not specified
    name="nutrition_agent",
    instruction=return_instructions_nutrition(),
)
