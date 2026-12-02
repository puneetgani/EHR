"""
Fitness agent for providing exercise recommendations and workout plans.
"""

import os
from google.adk.agents import Agent
from .prompts import return_instructions_fitness

# Define the fitness agent
root_agent = Agent(
    model=os.getenv("FITNESS_AGENT_MODEL", "gemini-2.0-flash"),  # Default to Gemini 2.0 Flash if not specified
    name="fitness_agent",
    instruction=return_instructions_fitness(),
)
