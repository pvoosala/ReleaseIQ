import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

from src.jira_service import get_issues_dataframe
from src.release_health import calculate_release_health

df = get_issues_dataframe()

health = calculate_release_health(df)

print(health)