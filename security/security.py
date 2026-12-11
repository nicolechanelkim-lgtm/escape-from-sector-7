"""Cyber Pack: input validation, audit logging, save/load with tamper check."""

import hashlib
import hmac
import json
from datetime import datetime

LOG_FILE = "audit_log.txt"
SAVE_FILE = "savegame.json"
# Demo key. A real project would not hard-code this.
SECRET_KEY = b"sector7-demo-key"


def audit(event, details=""):
    """Append one timestamped line to audit_log.txt. Never crashes the game."""
    stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = stamp + " - " + event
    if details:
        line += " - " + details
    try:
        with open(LOG_FILE, "a", encoding="utf-8") as log:
            log.write(line + "\n")
    except OSError:
        pass


def get_choice(low, high, prompt=None):
    """Ask for a whole number in [low, high] until the player gives one."""
    if prompt is None:
        prompt = "Enter a number (" + str(low) + "-" + str(high) + "): "
    while True:
        raw = input(prompt)
        try:
            value = int(raw.strip())
            if low <= value <= high:
                return value
        except ValueError:
            pass
        print("Invalid choice. Please enter a number from "
              + str(low) + " to " + str(high) + ".")
        audit("INPUT_INVALID", "Entered=" + repr(raw[:20]))


def _sign(payload):
    return hmac.new(SECRET_KEY, payload.encode("utf-8"),
                    hashlib.sha256).hexdigest()


def save_game(state):
    """Write the state plus an HMAC-SHA256 signature. Returns True/False."""
    payload = json.dumps(state, sort_keys=True)
    try:
        with open(SAVE_FILE, "w", encoding="utf-8") as f:
            json.dump({"data": payload, "hash": _sign(payload)}, f)
    except OSError:
        audit("SAVE_ATTEMPT", "FAIL - Reason=WRITE_ERROR")
        return False
    audit("SAVE_ATTEMPT", "SUCCESS - File=" + SAVE_FILE)
    return True


def load_game():
    """Return the saved state dict, or None if missing/corrupt/tampered."""
    try:
        with open(SAVE_FILE, "r", encoding="utf-8") as f:
            wrapper = json.load(f)
        payload = wrapper["data"]
        saved_hash = wrapper["hash"]
    except FileNotFoundError:
        print("No save file found.")
        audit("LOAD_ATTEMPT", "FAIL - Reason=NO_SAVE")
        return None
    except (OSError, ValueError, KeyError, TypeError):
        print("Save file is unreadable.")
        audit("LOAD_ATTEMPT", "FAIL - Reason=CORRUPT")
        return None

    if not isinstance(payload, str) or not isinstance(saved_hash, str) \
            or not hmac.compare_digest(_sign(payload), saved_hash):
        print("Save file failed the integrity check. It was modified.")
        audit("LOAD_ATTEMPT", "FAIL - Reason=SAVE_TAMPERED")
        return None
    try:
        state = json.loads(payload)
    except ValueError:
        audit("LOAD_ATTEMPT", "FAIL - Reason=CORRUPT")
        return None
    audit("LOAD_ATTEMPT", "SUCCESS - File=" + SAVE_FILE)
    return state
