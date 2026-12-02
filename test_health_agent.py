#!/usr/bin/env python3
"""
Test script for the health agent system.
"""

import os
import asyncio
import dotenv
import google.generativeai as genai
from health_agent import root_agent

def setup_environment():
    """Load environment variables and configure API."""
    # Load environment variables from .env file
    dotenv.load_dotenv()
    
    # Configure Google Generative AI with API key
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key or api_key == "your_google_api_key_here":
        raise ValueError("GOOGLE_API_KEY is not set or is still the default value. Please run 'python setup_api_key.py' to set your Google API key.")
    
    genai.configure(api_key=api_key)
    print("Environment configured successfully.")

async def test_agent():
    """Test the health agent with a simple question."""
    # Setup environment variables and API configuration
    setup_environment()
    
    print("Testing Health Agent System...")
    
    # Test question
    test_question = "What are some healthy breakfast options for someone trying to lose weight?"
    
    print(f"\nTest Question: {test_question}")
    print("\nProcessing question...")
    
    try:
        response = await root_agent.generate_content_async(test_question)
        
        print("\nAgent Response:")
        print(response.text)
        
        print("\nTest completed successfully!")
    except Exception as e:
        print(f"\nError testing health agent: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    asyncio.run(test_agent())
