import sys
import os

# Add current directory to PYTHONPATH so that 'src' is recognized
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from src.frameworks.cli.cli_app import run_cli

def main():
    print("=========================================================================")
    print("Hospital Management System - CLI Mode")
    print("=========================================================================")
    run_cli()

if __name__ == "__main__":
    main()