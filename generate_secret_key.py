#!/usr/bin/env python
"""
Django SECRET_KEY Generator and .env Updater

This script generates a new cryptographically secure SECRET_KEY for Django
and updates the .env file automatically.

Usage:
    python generate_secret_key.py
"""

import os
import sys
from pathlib import Path


def generate_secret_key(length=50):
    """
    Generate a cryptographically secure random SECRET_KEY.
    
    Uses Django's get_random_secret_key if available, otherwise uses
    Python's secrets module to generate a random key.
    
    Args:
        length (int): Length of the secret key (default: 50)
    
    Returns:
        str: A random secret key
    """
    try:
        # Try to use Django's built-in key generator
        from django.core.management.utils import get_random_secret_key
        return get_random_secret_key()
    except ImportError:
        # Fallback to manual generation using secrets module
        import secrets
        import string
        
        # Characters allowed in Django secret keys
        chars = string.ascii_letters + string.digits + string.punctuation
        # Remove characters that might cause issues in .env files
        chars = chars.replace('"', '').replace("'", '').replace('\\', '').replace('`', '')
        
        return ''.join(secrets.choice(chars) for _ in range(length))


def update_env_file(new_secret_key):
    """
    Update the SECRET_KEY in the .env file.
    
    Args:
        new_secret_key (str): The new secret key to set
    
    Returns:
        bool: True if successful, False otherwise
    """
    # Get the project root directory (where this script is located)
    project_root = Path(__file__).resolve().parent
    env_file_path = project_root / '.env'
    
    # Check if .env file exists
    if not env_file_path.exists():
        print(f"❌ Error: .env file not found at {env_file_path}")
        print("   Please make sure the .env file exists in the project root.")
        return False
    
    try:
        # Read the current content
        with open(env_file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        
        # Flag to track if we found and updated the SECRET_KEY
        key_found = False
        updated_lines = []
        
        # Process each line
        for line in lines:
            # Check if this line contains SECRET_KEY
            if line.strip().startswith('SECRET_KEY='):
                # Replace the entire line with the new key
                updated_lines.append(f'SECRET_KEY={new_secret_key}\n')
                key_found = True
                print(f"✓ Found SECRET_KEY line: {line.strip()[:30]}...")
            else:
                # Keep the line as is
                updated_lines.append(line)
        
        if not key_found:
            print("⚠️  Warning: SECRET_KEY not found in .env file.")
            print("   Adding SECRET_KEY at the beginning of the file...")
            updated_lines.insert(0, f'SECRET_KEY={new_secret_key}\n')
        
        # Write the updated content back to the file
        with open(env_file_path, 'w', encoding='utf-8') as f:
            f.writelines(updated_lines)
        
        return True
        
    except PermissionError:
        print(f"❌ Error: Permission denied when trying to write to {env_file_path}")
        print("   Please check file permissions and try again.")
        return False
    except Exception as e:
        print(f"❌ Error: An unexpected error occurred: {str(e)}")
        return False


def main():
    """Main function to generate and update SECRET_KEY."""
    print("=" * 60)
    print("Django SECRET_KEY Generator")
    print("=" * 60)
    print()
    
    # Generate new secret key
    print("🔑 Generating new SECRET_KEY...")
    new_key = generate_secret_key()
    print(f"✓ Generated: {new_key[:20]}...{new_key[-10:]} ({len(new_key)} characters)")
    print()
    
    # Update .env file
    print("📝 Updating .env file...")
    if update_env_file(new_key):
        print()
        print("=" * 60)
        print("✅ SUCCESS! SECRET_KEY has been updated successfully.")
        print("=" * 60)
        print()
        print("📋 Important Notes:")
        print("   1. The old SECRET_KEY has been replaced")
        print("   2. All other .env settings remain unchanged")
        print("   3. Restart your Django server for changes to take effect")
        print("   4. Keep this key secret and never commit it to version control")
        print()
        print(f"🔐 New SECRET_KEY: {new_key}")
        print()
        return 0
    else:
        print()
        print("=" * 60)
        print("❌ FAILED! Could not update the .env file.")
        print("=" * 60)
        print()
        print("You can manually set this key in your .env file:")
        print(f"SECRET_KEY={new_key}")
        print()
        return 1


if __name__ == '__main__':
    sys.exit(main())
