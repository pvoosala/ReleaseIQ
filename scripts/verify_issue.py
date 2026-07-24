import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from jira_connection import get_jira_client

ISSUE_KEY = "KAN-105"   # Change this if needed

jira = get_jira_client()

issue = jira.issue(ISSUE_KEY)

print("=" * 50)
print("Issue Key :", issue.key)
print("Summary   :", issue.fields.summary)
print("Type      :", issue.fields.issuetype.name)
print("Status    :", issue.fields.status.name)
print("Priority  :", issue.fields.priority.name)

parent = getattr(issue.fields, "parent", None)
if parent:
    print("Parent    :", parent.key)
else:
    print("Parent    : None")

print("=" * 50)