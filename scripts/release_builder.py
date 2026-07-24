import sys
from pathlib import Path
DRY_RUN = False
# Add the project root to Python's module search path
project_root = Path(__file__).resolve().parent.parent
sys.path.append(str(project_root))


import json
from pathlib import Path

from src.jira_creator import (
    create_epic,
    create_story,
    create_task,
)

def load_release_definition():
    """Load the release definition from the JSON file."""
    json_file = Path(__file__).parent.parent / "data" / "release_2026_2.json"

    with open(json_file, "r", encoding="utf-8") as file:
        return json.load(file)


def build_release(release_data):
    """Build the release structure."""

    release = release_data["release"]

    print("\n" + "=" * 60)
    print(f"Building Release : {release['name']}")
    print(f"Version          : {release['version']}")
    print("=" * 60)

    if DRY_RUN:
        print("\n*** DRY RUN MODE - Nothing will be created in Jira ***\n")

    for epic in release_data["epics"][:1]:

        epic_key = create_epic(epic, DRY_RUN)

        for story in epic["stories"]:

            story_key = create_story(story, epic_key, DRY_RUN)

            for task in story["tasks"]:

                create_task(task, story_key, DRY_RUN)


def main():
    release_data = load_release_definition()
    build_release(release_data)


if __name__ == "__main__":
    main()