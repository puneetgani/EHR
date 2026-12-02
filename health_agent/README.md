# Health Agent System

A comprehensive multi-agent system for health assistance, built using Google's Agent Development Kit (ADK).

## Overview

The Health Agent System is designed to provide holistic health support through specialized sub-agents that handle different health domains:

- **Main Health Agent**: Coordinates between specialized sub-agents
- **Nutrition Agent**: Provides dietary advice and meal planning
- **Fitness Agent**: Offers exercise recommendations and workout plans
- **Medical Agent**: Provides general health information and symptom assessment
- **Mental Health Agent**: Offers wellness support and stress management techniques

## System Architecture

The system follows a hierarchical multi-agent architecture:

1. The main health agent receives user queries and determines which specialized domain(s) they fall under
2. It then delegates the query to the appropriate sub-agent(s)
3. The sub-agent processes the query and returns a specialized response
4. The main agent integrates responses from multiple sub-agents when necessary

## Requirements

- Python 3.9+
- Google ADK (Agent Development Kit)
- Access to Gemini or other LLM models

## Setup

1. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

2. Set up your Google API key:
   ```
   python setup_api_key.py
   ```
   This script will prompt you to enter your Google API key and update the .env file.

   Alternatively, you can manually edit the .env file and replace `your_google_api_key_here` with your actual API key.

3. Set up environment variables for the models (optional):
   The default models are set in the .env file. You can modify them if needed:
   ```
   ROOT_AGENT_MODEL=gemini-2.0-flash
   NUTRITION_AGENT_MODEL=gemini-2.0-flash
   FITNESS_AGENT_MODEL=gemini-2.0-flash
   MEDICAL_AGENT_MODEL=gemini-2.0-flash
   MENTAL_AGENT_MODEL=gemini-2.0-flash
   ```

4. Run the health agent system:
   ```
   python -m health_agent
   ```

   The system will start in interactive mode, allowing you to ask health-related questions. Type 'exit' to quit.

## Usage

The health agent can be used to:

- Get nutritional advice and meal planning suggestions
- Receive fitness recommendations and workout plans
- Access general medical information and symptom assessment
- Get mental health support and wellness practices

## Important Notes

- The system provides general information, not personalized medical advice
- For specific medical concerns, users should consult healthcare professionals
- The system maintains user privacy and handles health information with sensitivity

## Extending the System

The modular architecture allows for easy extension:

- Add new specialized sub-agents for additional health domains
- Enhance existing agents with more specialized tools
- Integrate with external health data sources or APIs
