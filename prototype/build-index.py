"""Compatibility command: rebuild the single team hub and entry redirects."""
from pathlib import Path
import runpy
runpy.run_path(str(Path(__file__).resolve().parent.parent / 'build-team-hub.py'), run_name='__main__')
