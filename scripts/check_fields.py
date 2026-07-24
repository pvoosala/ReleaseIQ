import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from jira_connection import get_jira_client
from config import PROJECT_KEY

jira = get_jira_client()

issues = jira.search_issues(
    f'project={PROJECT_KEY}',
    maxResults=1
)

issue = issues[0]

print("Issue:", issue.key)
print()

for field in issue.raw["fields"]:
    print(field)