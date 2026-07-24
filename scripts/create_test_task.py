import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

from src.jira_creator import create_task

create_task(
    "ReleaseIQ API Connection Test",
    dry_run=False
)