import pandas as pd
from jira_connection import get_jira_client
from config import PROJECT_KEY

jira = get_jira_client()

df = pd.read_csv("../data/sample_issues.csv")

for _, row in df.iterrows():
    issue = jira.create_issue(
        project=PROJECT_KEY,
        summary=row["Summary"],
        issuetype={"name": row["Type"]}
    )

    print(f"✅ Created {issue.key} - {row['Summary']}")