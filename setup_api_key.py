#!/usr/bin/env python3
"""
Script to set up the Google API key in the .env file.
"""

import os
import re

def update_api_key():
    """Update the Google API key in the .env file."""
    # Check if .env file exists
    if not os.path.exists('.env'):
        print("Error: .env file not found. Please make sure you're in the correct directory.")
        return
    
    # Get API key from user
    api_key = input("Enter your Google API key: ").strip()
    
    if not api_key:
        print("Error: API key cannot be empty.")
        return
    
    # Read the current .env file
    with open('.env', 'r') as file:
        env_content = file.read()
    
    # Update the API key
    if 'GOOGLE_API_KEY=' in env_content:
        # Replace existing API key
        updated_content = re.sub(
            r'GOOGLE_API_KEY=.*',
            f'GOOGLE_API_KEY={api_key}',
            env_content
        )
    else:
        # Add API key if not present
        updated_content = env_content + f'\nGOOGLE_API_KEY={api_key}\n'
    
    # Write the updated content back to the .env file
    with open('.env', 'w') as file:
        file.write(updated_content)
    
    print("Google API key has been successfully updated in the .env file.")
    print("You can now run the health agent system with: python -m health_agent")

if __name__ == "__main__":
    update_api_key()
