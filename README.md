# Health Agent System

A comprehensive multi-agent system for health assistance, built using Google's Agent Development Kit (ADK).

## Quick Start

1. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

2. Set up your Google API key:
   ```
   python setup_api_key.py
   ```
   This script will prompt you to enter your Google API key and update the .env file.

3. Run the health agent system:

   **Option 1**: Using the Python module directly:
   ```
   python -m health_agent
   ```

   **Option 2**: Using the ADK CLI (recommended):
   ```
   adk run health_agent
   ```

   **Option 3**: Using the helper script:
   ```
   python run_health_agent.py
   ```

4. Test the health agent with a simple question:
   ```
   python test_health_agent.py
   ```
   This will run a simple test to verify that the agent is working correctly.

## Features

- **Comprehensive Health Support**: Get assistance with nutrition, fitness, medical information, and mental wellness
- **Specialized Expertise**: Each sub-agent has deep knowledge in its health domain
- **Interactive Interface**: Ask questions naturally and receive detailed responses
- **Evidence-Based Information**: All advice is grounded in established health science
- **Powered by Gemini 2.0 Flash**: All agents use Google's advanced gemini-2.0-flash model for fast, accurate responses

## System Architecture

The Health Agent System uses a multi-agent architecture with:

- **Main Health Agent**: Coordinates between specialized sub-agents
- **Nutrition Agent**: Provides dietary advice and meal planning
- **Fitness Agent**: Offers exercise recommendations and workout plans
- **Medical Agent**: Provides general health information and symptom assessment
- **Mental Health Agent**: Offers wellness support and stress management techniques

## Important Notes

- The system provides general information, not personalized medical advice
- For specific medical concerns, users should consult healthcare professionals
- The system maintains user privacy and handles health information with sensitivity

## Detailed Documentation

For more detailed information about the system, see the [health_agent/README.md](health_agent/README.md) file.


## Data and models

Data, models, credentials, and any patient or clinical records are not included in this repository.
