import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

from jira_connection import get_jira_client

jira = get_jira_client()

for field in jira.fields():
    print(f"{field['id']:20} {field['name']}")