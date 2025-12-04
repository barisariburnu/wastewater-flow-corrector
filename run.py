#!/usr/bin/env python3
"""
Wastewater Flow Corrector - Entry point script
"""
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

# Import main function directly (src is now in path)
import main

if __name__ == "__main__":
    main.main()
