from jira_connection import get_jira_client
import random

jira = get_jira_client()

# Fetch all issues
issues = jira.search_issues("project = KAN", maxResults=200)

statuses = [
    "To Do",
    "In Progress",
    "Done"
]

priorities = [
    "Highest",
    "High",
    "Medium",
    "Low"
]

for issue in issues:

    # -------------------------
    # Update Status
    # -------------------------
    transitions = jira.transitions(issue)

    target_status = random.choices(
        statuses,
        weights=[15, 35, 50],   # 15% To Do, 35% In Progress, 50% Done
        k=1
    )[0]

    for transition in transitions:
        if transition["to"]["name"] == target_status:
            jira.transition_issue(issue, transition["id"])
            break

    # -------------------------
    # Update Priority
    # -------------------------
    priority = random.choice(priorities)

    issue.update(fields={
        "priority": {"name": priority}
    })

print("✅ Jira issues updated successfully!")