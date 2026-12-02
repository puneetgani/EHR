"""
Mental health agent for providing wellness support and stress management techniques.
"""

import os
from google.adk.agents import Agent
from .prompts import return_instructions_mental

# Define the mental health agent
root_agent = Agent(
    model=os.getenv("MENTAL_AGENT_MODEL", "gemini-2.0-flash"),  # Default to Gemini 2.0 Flash if not specified
    name="mental_health_agent",
    instruction=return_instructions_mental(),
)
