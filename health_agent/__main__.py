"""
Main entry point for the health agent system.
"""

import os
import asyncio
import dotenv
import google.generativeai as genai
from .agent import root_agent

def setup_environment():
    """Load environment variables and configure API."""
    # Load environment variables from .env file
    dotenv.load_dotenv()

    # Configure Google Generative AI with API key
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise ValueError("GOOGLE_API_KEY environment variable is not set. Please add it to your .env file.")

    genai.configure(api_key=api_key)
    print("Environment configured successfully.")

async def main():
    """Run the health agent system."""
    # Setup environment variables and API configuration
    setup_environment()

    print("Starting Health Agent System...")

    # Interactive mode
    print("\nHealth Agent Interactive Mode (type 'exit' to quit)\n")

    while True:
        user_input = input("\nYour health question: ")

        if user_input.lower() in ["exit", "quit", "q"]:
            print("Exiting Health Agent System. Goodbye!")
            break

        print("\nProcessing your question...")
        response = await root_agent.generate_content_async(user_input)

        print("\nAgent Response:")
        print(response.text)

if __name__ == "__main__":
    asyncio.run(main())
