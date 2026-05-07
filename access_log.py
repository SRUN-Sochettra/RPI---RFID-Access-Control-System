# access_log.py
"""
Simple logging module to record access attempts.
Writes to a local file on the Pico's filesystem.
"""
import utime
import os

LOG_FILE = "access.log"

def init_log():
    """Initializes the log file if it doesn't exist."""
    try:
        os.stat(LOG_FILE)
    except OSError:
        with open(LOG_FILE, "w") as f:
            f.write("=== Access Log ===\n")

def log_event(uid, name, event_type):
    """
    Records an access event to the log file.
    
    Args:
        uid (list): The UID of the scanned card
        name (str): The name associated with the card (if any)
        event_type (str): "GRANTED" or "DENIED"
    """
    timestamp = utime.localtime()
    # Format: YYYY-MM-DD HH:MM:SS
    time_str = "{:04d}-{:02d}-{:02d} {:02d}:{:02d}:{:02d}".format(
        timestamp[0], timestamp[1], timestamp[2],
        timestamp[3], timestamp[4], timestamp[5]
    )
    uid_str = "-".join([str(x) for x in uid])
    name_str = name if name else "Unknown"
    
    log_entry = "[{}] {} - UID: {} ({})\n".format(time_str, event_type, uid_str, name_str)
    
    try:
        with open(LOG_FILE, "a") as f:
            f.write(log_entry)
        print("Logged:", log_entry.strip())
    except Exception as e:
        print("Log error:", e)

def get_total_scans():
    """Counts the total number of scans in the log file."""
    try:
        with open(LOG_FILE, "r") as f:
            lines = f.readlines()
            # Subtract 1 for the header
            return max(0, len(lines) - 1)
    except OSError:
        return 0
