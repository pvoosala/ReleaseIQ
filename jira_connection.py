from jira import JIRA
from config import JIRA_URL, EMAIL, API_TOKEN


def get_jira_client():
    return JIRA(
        server=JIRA_URL,
        basic_auth=(EMAIL, API_TOKEN)
    )