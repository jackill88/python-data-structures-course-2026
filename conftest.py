"""Shared pytest fixtures for the course."""

import sys
from pathlib import Path

# Allow imports from module challenge folders.
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
