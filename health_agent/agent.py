"""
Main health agent that coordinates between specialized health sub-agents.
"""

import os
from datetime import date
from google.adk.agents import Agent
from google.adk.agents.callback_context import CallbackContext
from google.adk.tools import load_artifacts

from .sub_agents import nutrition_agent, fitness_agent, medical_agent, mental_agent
from .prompts import return_instructions_root
from .tools import call_nutrition_agent, call_fitness_agent, call_medical_agent, call_mental_agent

date_today = date.today()

def setup_before_agent_call(callback_context: CallbackContext):
    """Setup the agent with necessary context."""
    # Initialize user health profile if not already present
    if "user_health_profile" not in callback_context.state:
        # Default empty profile - would be populated with real data in a production system
        callback_context.state["user_health_profile"] = {
            "age": None,
            "height": None,
            "weight": None,
            "medical_conditions": [],
            "allergies": [],
            "medications": [],
            "fitness_goals": [],
            "dietary_preferences": []
        }

    # Update the agent instruction with user profile if available
    profile = callback_context.state["user_health_profile"]
    profile_str = "\n".join([f"{k}: {v}" for k, v in profile.items() if v])

    callback_context._invocation_context.agent.instruction = (
        return_instructions_root()
        + f"""
---------  User Health Profile ---------
{profile_str}
"""
    )

# Define the main health agent
root_agent = Agent(
    model=os.getenv("ROOT_AGENT_MODEL", "gemini-2.0-flash"),  # Default to Gemini 2.0 Flash if not specified
    name="health_multiagent",
    instruction=return_instructions_root(),
    global_instruction=(
        f"""
You are a comprehensive Health Assistant Multi-Agent System.
Today's date: {date_today}
"""
    ),
    sub_agents=[nutrition_agent, fitness_agent, medical_agent, mental_agent],
    tools=[
        call_nutrition_agent,
        call_fitness_agent,
        call_medical_agent,
        call_mental_agent,
        load_artifacts,
    ],
    before_agent_callback=setup_before_agent_call,
)
