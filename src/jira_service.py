import pandas as pd
from jira_connection import get_jira_client
from config import PROJECT_KEY


def get_issues_dataframe():
    """
    Returns all Jira issues as a pandas DataFrame.
    """

    jira = get_jira_client()

    issues = jira.search_issues(
        f'project = {PROJECT_KEY}',
        maxResults=500
    )

    data = []

    for issue in issues:
        data.append({
            "Key": issue.key,
            "Summary": issue.fields.summary,
            "Type": issue.fields.issuetype.name,
            "Status": issue.fields.status.name,
            "Priority": issue.fields.priority.name if issue.fields.priority else "None",
            "Assignee": issue.fields.assignee.displayName if issue.fields.assignee else "Unassigned"
        })

    return pd.DataFrame(data)


def get_epics():
    df = get_issues_dataframe()
    return df[df["Type"] == "Epic"]


def get_stories():
    df = get_issues_dataframe()
    return df[df["Type"] == "Story"]


def get_tasks():
    df = get_issues_dataframe()
    return df[df["Type"] == "Task"]


def get_release_summary():
    df = get_issues_dataframe()

    return {
        "Total Issues": len(df),
        "Epics": len(df[df["Type"] == "Epic"]),
        "Stories": len(df[df["Type"] == "Story"]),
        "Tasks": len(df[df["Type"] == "Task"]),
        "Completed": len(df[df["Status"] == "Done"]),
        "In Progress": len(df[df["Status"] == "In Progress"]),
        "To Do": len(df[df["Status"] == "To Do"])
    }