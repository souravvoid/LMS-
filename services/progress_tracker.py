# backend/services/progress_tracker.py
import json
import os

PROGRESS_FILE = "data/progress.json"
os.makedirs("data", exist_ok=True)

# Ensure file exists
if not os.path.exists(PROGRESS_FILE):
    with open(PROGRESS_FILE, "w") as f:
        json.dump({}, f)

def get_progress(user_id: str) -> list:
    """
    Returns list of completed pattern IDs for a user.
    """
    with open(PROGRESS_FILE, "r") as f:
        data = json.load(f)
    return data.get(user_id, [])

def update_progress(user_id: str, pattern_id: int):
    """
    Adds a completed pattern to the user's progress.
    """
    with open(PROGRESS_FILE, "r") as f:
        data = json.load(f)
    if user_id not in data:
        data[user_id] = []
    if pattern_id not in data[user_id]:
        data[user_id].append(pattern_id)
    with open(PROGRESS_FILE, "w") as f:
        json.dump(data, f)
