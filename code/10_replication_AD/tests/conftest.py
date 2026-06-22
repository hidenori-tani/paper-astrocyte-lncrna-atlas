"""conftest.py for tests/ — add parent dir (code/10_replication_AD/) to sys.path."""
import sys
import os

# Add the parent directory (code/10_replication_AD/) so fetch_cohort2 is importable
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
