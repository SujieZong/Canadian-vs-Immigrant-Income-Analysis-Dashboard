#!/usr/bin/env python3
"""
Main entry point for the Canadian vs Immigrant Income Analysis Dashboard.

CS5001 Final Project - Fall 2024
Author: Sujie Zong
"""

import sys
import os

# Add the src directory to the Python path so we can import our modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from data_dashboard import main

if __name__ == "__main__":
    main()