from src.jira_service import get_issues_dataframe

df = get_issues_dataframe()

print(df.head())
print(f"\nTotal Issues: {len(df)}")