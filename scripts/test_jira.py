import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

from jira_connection import get_jira_client

jira = get_jira_client()

print("=" * 50)

project = jira.project("KAN")

print(f"Project Name : {project.name}")
print(f"Project Key  : {project.key}")

print("=" * 50)

print("\nAvailable Issue Types:\n")

for issue_type in project.issueTypes:
    print(f"- {issue_type.name}")