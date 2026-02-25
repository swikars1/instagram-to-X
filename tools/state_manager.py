import json
import os
from datetime import datetime

STATE_FILE = ".tmp/posted_history.json"

def init_state():
    """Ensure state file exists and is valid JSON."""
    os.makedirs(".tmp", exist_ok=True)
    if not os.path.exists(STATE_FILE):
        with open(STATE_FILE, "w") as f:
            json.dump({"posted_ids": [], "last_run": None}, f)
    else:
        try:
            with open(STATE_FILE, "r") as f:
                json.load(f)
        except json.JSONDecodeError:
            # File is corrupted, backup and recreate
            backup_file = f".tmp/posted_history_corrupted_{datetime.now().strftime('%Y%m%d%H%M%S')}.json"
            os.rename(STATE_FILE, backup_file)
            init_state()

def is_post_new(post_id):
    """Check if the post_id has NOT been posted yet."""
    init_state()
    with open(STATE_FILE, "r") as f:
        data = json.load(f)
    return post_id not in data.get("posted_ids", [])

def mark_as_posted(post_id):
    """Add post_id to the history file to prevent duplicate posting."""
    init_state()
    with open(STATE_FILE, "r") as f:
        data = json.load(f)
        
    if post_id not in data.get("posted_ids", []):
        data.setdefault("posted_ids", []).append(post_id)
        data["last_run"] = datetime.now().isoformat()
        
        with open(STATE_FILE, "w") as f:
            json.dump(data, f, indent=4)
        return True
    return False

if __name__ == "__main__":
    # Test cases
    print(f"Is 'test1' new? {is_post_new('test1')}")
    print("Marking 'test1' as posted...")
    mark_as_posted('test1')
    print(f"Is 'test1' new? {is_post_new('test1')}")
