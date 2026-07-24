import sys
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

from jira_connection import get_jira_client
from config import PROJECT_KEY

jira = get_jira_client()

issues = jira.search_issues(
    f'project = {PROJECT_KEY}',
    maxResults=10
)

for issue in issues:
    print("-" * 50)
    print("Key      :", issue.key)
    print("Summary  :", issue.fields.summary)
    print("Assignee :", issue.fields.assignee)