from jira_connection import get_jira_client

jira = get_jira_client()

fields = jira.fields()

for field in fields:
    print(f"{field['id']} --> {field['name']}")