from jira_connection import get_jira_client

epic_counter = 100
story_counter = 200


def create_issue(issue_type, summary, description=""):
    """
    Generic function to create any Jira issue.
    """

    jira = get_jira_client()

    issue = jira.create_issue(
        fields={
            "project": {"key": "KAN"},
            "summary": summary,
            "description": description,
            "issuetype": {"name": issue_type},
        }
    )

    print(f"✅ {issue_type} created: {issue.key}")

    return issue.key


def create_epic(epic, dry_run=True):
    """
    Create an Epic.
    """

    if dry_run:
        print(f"[DRY RUN] Create Epic : {epic['name']}")
        return "KAN-EPIC"

    return create_issue(
        issue_type="Epic",
        summary=epic["name"],
        description=f"""Epic created by ReleaseIQ

Priority: {epic['priority']}
""",
    )


def create_story(story, epic_key, dry_run=True):
    """
    Create a Story.
    """

    if dry_run:
        print(f"   [DRY RUN] Create Story : {story['name']}")
        return "KAN-STORY"

    return create_issue(
        issue_type="Story",
        summary=story["name"],
        description=f"""Story created by ReleaseIQ

Parent Epic: {epic_key}
""",
    )


def create_task(task, story_key=None, dry_run=True):
    """
    Create a Task.
    """

    if dry_run:
        print(f"      [DRY RUN] Create Task : {task}")
        return None

    return create_issue(
        issue_type="Task",
        summary=task,
        description=f"""Task created by ReleaseIQ

Parent Story: {story_key}
""",
    )