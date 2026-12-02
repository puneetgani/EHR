"""
Tools for the main health agent to communicate with sub-agents.
"""

from google.adk.tools import ToolContext
from google.adk.tools.agent_tool import AgentTool

from .sub_agents import nutrition_agent, fitness_agent, medical_agent, mental_agent

async def call_nutrition_agent(
    question: str,
    tool_context: ToolContext,
):
    """Tool to call the nutrition agent."""
    print(f"\nCalling nutrition agent with question: {question}")
    
    agent_tool = AgentTool(agent=nutrition_agent)
    nutrition_agent_output = await agent_tool.run_async(
        args={"request": question}, tool_context=tool_context
    )
    
    tool_context.state["nutrition_agent_output"] = nutrition_agent_output
    return nutrition_agent_output

async def call_fitness_agent(
    question: str,
    tool_context: ToolContext,
):
    """Tool to call the fitness agent."""
    print(f"\nCalling fitness agent with question: {question}")
    
    agent_tool = AgentTool(agent=fitness_agent)
    fitness_agent_output = await agent_tool.run_async(
        args={"request": question}, tool_context=tool_context
    )
    
    tool_context.state["fitness_agent_output"] = fitness_agent_output
    return fitness_agent_output

async def call_medical_agent(
    question: str,
    tool_context: ToolContext,
):
    """Tool to call the medical agent."""
    print(f"\nCalling medical agent with question: {question}")
    
    agent_tool = AgentTool(agent=medical_agent)
    medical_agent_output = await agent_tool.run_async(
        args={"request": question}, tool_context=tool_context
    )
    
    tool_context.state["medical_agent_output"] = medical_agent_output
    return medical_agent_output

async def call_mental_agent(
    question: str,
    tool_context: ToolContext,
):
    """Tool to call the mental health agent."""
    print(f"\nCalling mental health agent with question: {question}")
    
    agent_tool = AgentTool(agent=mental_agent)
    mental_agent_output = await agent_tool.run_async(
        args={"request": question}, tool_context=tool_context
    )
    
    tool_context.state["mental_agent_output"] = mental_agent_output
    return mental_agent_output
