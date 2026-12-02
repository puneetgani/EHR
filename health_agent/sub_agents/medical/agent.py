"""
Medical agent for providing general health information and symptom assessment.
"""

import os
from google.adk.agents import Agent
from .prompts import return_instructions_medical

# Define the medical agent
root_agent = Agent(
    model=os.getenv("MEDICAL_AGENT_MODEL", "gemini-2.0-flash"),  # Default to Gemini 2.0 Flash if not specified
    name="medical_agent",
    instruction=return_instructions_medical(),
)
