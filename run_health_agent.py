#!/usr/bin/env python3
"""
Script to run the health agent using the ADK CLI.
"""

import os
import sys
import dotenv
import subprocess

def main():
    """Run the health agent using the ADK CLI."""
    # Load environment variables from .env file
    dotenv.load_dotenv()
    
    # Check if Google API key is set
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key or api_key == "your_google_api_key_here":
        print("Error: GOOGLE_API_KEY is not set or is still the default value.")
        print("Please run 'python setup_api_key.py' to set your Google API key.")
        return 1
    
    # Run the health agent using the ADK CLI
    try:
        subprocess.run(["adk", "run", "health_agent"], check=True)
    except subprocess.CalledProcessError as e:
        print(f"Error running health agent: {e}")
        return 1
    except FileNotFoundError:
        print("Error: ADK CLI not found. Please install the Google ADK.")
        print("You can install it with: pip install google-adk")
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
