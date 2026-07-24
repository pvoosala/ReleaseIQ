import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

from src.release_health import calculate_release_health

health = calculate_release_health()

print("\nRelease Health\n")

for key, value in health.items():
    print(f"{key:<20}: {value}")