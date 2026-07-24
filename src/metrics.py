import pandas as pd


# ----------------------------------------------------------
# Overall Release Metrics
# ----------------------------------------------------------

def calculate_release_metrics(df):
    """
    Calculate overall release metrics.
    """

    total = len(df)

    completed = len(df[df["Status"] == "Done"])

    in_progress = len(df[df["Status"] == "In Progress"])

    todo = total - completed - in_progress

    epics = len(df[df["Type"] == "Epic"])

    stories = len(df[df["Type"] == "Story"])

    tasks = len(df[df["Type"] == "Task"])

    completion = round((completed / total) * 100, 2) if total else 0

    return {
        "Total Issues": total,
        "Epics": epics,
        "Stories": stories,
        "Tasks": tasks,
        "Completed": completed,
        "In Progress": in_progress,
        "To Do": todo,
        "Completion %": completion
    }


# ----------------------------------------------------------
# Status Distribution
# ----------------------------------------------------------

def get_status_counts(df):
    """
    Returns:
        Status | Count
    """

    status = (
        df["Status"]
        .value_counts()
        .rename_axis("Status")
        .reset_index(name="Count")
    )

    return status


# ----------------------------------------------------------
# Issue Type Distribution
# ----------------------------------------------------------

def get_issue_type_counts(df):
    """
    Returns:
        Type | Count
    """

    issue_types = (
        df["Type"]
        .value_counts()
        .rename_axis("Type")
        .reset_index(name="Count")
    )

    return issue_types


# ----------------------------------------------------------
# Priority Distribution
# ----------------------------------------------------------

def get_priority_counts(df):
    """
    Returns:
        Priority | Count
    """

    priority = (
        df["Priority"]
        .value_counts()
        .rename_axis("Priority")
        .reset_index(name="Count")
    )

    return priority


# ----------------------------------------------------------
# Assignee Workload
# ----------------------------------------------------------

def get_assignee_workload(df):

    workload = (
        df["Assignee"]
        .fillna("Unassigned")
        .value_counts()
        .rename_axis("Assignee")
        .reset_index(name="Issues")
    )

    return workload


# ----------------------------------------------------------
# Open High Priority Issues
# ----------------------------------------------------------

def get_open_high_priority(df):

    high_priority = df[
        (df["Priority"] == "High") &
        (df["Status"] != "Done")
    ]

    if high_priority.empty:
        return pd.DataFrame(
            columns=[
                "Key",
                "Summary",
                "Status",
                "Priority",
                "Assignee"
            ]
        )

    return high_priority[
        [
            "Key",
            "Summary",
            "Status",
            "Priority",
            "Assignee"
        ]
    ]


# ----------------------------------------------------------
# Release Insights
# ----------------------------------------------------------

def get_release_insights(df):

    total = len(df)

    completed = len(df[df["Status"] == "Done"])

    open_issues = total - completed

    high = len(
        df[
            (df["Priority"] == "High") &
            (df["Status"] != "Done")
        ]
    )

    medium = len(
        df[
            (df["Priority"] == "Medium") &
            (df["Status"] != "Done")
        ]
    )

    low = len(
        df[
            (df["Priority"] == "Low") &
            (df["Status"] != "Done")
        ]
    )

    return {
        "Total": total,
        "Completed": completed,
        "Open": open_issues,
        "High": high,
        "Medium": medium,
        "Low": low
    }


# ----------------------------------------------------------
# Release Summary
# ----------------------------------------------------------

def get_release_summary(df):

    metrics = calculate_release_metrics(df)

    return (
        f"Release contains {metrics['Total Issues']} issues. "
        f"{metrics['Completed']} are completed. "
        f"{metrics['In Progress']} are currently in progress. "
        f"{metrics['To Do']} remain to be completed. "
        f"Overall completion is {metrics['Completion %']}%."
    )