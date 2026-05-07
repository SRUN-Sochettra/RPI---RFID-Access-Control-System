# user_manager.py
"""
Handles persistent storage of authorized users using a JSON file.
Allows adding new cards at runtime.
"""
import json
import config

USERS_FILE = "users.json"

def load_users():
    """Loads users from JSON file, falls back to config.AUTHORIZED_USERS."""
    try:
        with open(USERS_FILE, "r") as f:
            return json.load(f)
    except (OSError, ValueError):
        # Fallback to defaults
        return config.AUTHORIZED_USERS.copy()

def save_users(users_list):
    """Saves the user list to JSON file."""
    try:
        with open(USERS_FILE, "w") as f:
            json.dump(users_list, f)
        return True
    except OSError as e:
        print("Error saving users:", e)
        return False

def add_user(uid, name):
    """Adds a new user to the persistent storage if not already present."""
    users = load_users()
    for u in users:
        if u["uid"] == uid:
            return False # Already exists
    
    users.append({"uid": uid, "name": name})
    save_users(users)
    return True

def is_authorized(uid):
    """
    Checks if a UID is in the authorized list.
    Returns:
        tuple: (True/False, user_name)
    """
    users = load_users()
    for u in users:
        if u["uid"] == uid:
            return True, u.get("name", "Unknown")
    return False, None
