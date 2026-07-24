import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

from src.jira_service import get_issues_dataframe
from src.metrics import calculate_release_metrics

# Read issues from Jira
df = get_issues_dataframe()

# Calculate metrics
metrics = calculate_release_metrics(df)

print("\n========== Release Metrics ==========\n")

for key, value in metrics.items():
    print(f"{key:<20}: {value}")

print("\n=====================================")