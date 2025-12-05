#!/usr/bin/env python
"""
Django's command-line utility for administrative tasks.

This script serves as the entry point for all Django management commands.
It automatically loads environment variables and sets up the Django settings module.
"""
import os
import sys
from pathlib import Path

# Add the project root to Python path
BASE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE_DIR))


def main() -> None:
    """Run administrative tasks."""
    # Load environment variables from .env file
    try:
        from dotenv import load_dotenv
        env_file = BASE_DIR / '.env'
        if env_file.exists():
            load_dotenv(env_file)
        else:
            print("Warning: .env file not found. Using environment variables.")
    except ImportError:
        pass

    # Set default Django settings module
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings.development')
    
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
