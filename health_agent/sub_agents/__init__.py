"""
Sub-agents for the health agent system.
"""

from .nutrition.agent import root_agent as nutrition_agent
from .fitness.agent import root_agent as fitness_agent
from .medical.agent import root_agent as medical_agent
from .mental.agent import root_agent as mental_agent

__all__ = ["nutrition_agent", "fitness_agent", "medical_agent", "mental_agent"]