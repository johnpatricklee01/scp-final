import json
import hashlib # used to create a SHA-256 hash ( integrity check) 
from pathlib import Path
from content.story import SCENES
from systems.inventory import ITEMS

SAVE_PATH = Path("savegame.json") # where the save file is stored


def save_game(state):
    """Save a JSON dictionary with its SHA-256 digest."""
    try: # sort_keys makes the JSON text consistent so the same data always gives the same hash
        payload = json.dumps(state, indent=2, sort_keys=True)
        digest = hashlib.sha256(payload.encode("utf-8")).hexdigest() # stores the data and its hash together in one file
        SAVE_PATH.write_text(json.dumps({"data": state, "hash": digest}, indent=2), encoding="utf-8")
        print("Game saved.")
        return True
    except OSError: # file problems ( permissions, disk full,etc. )
        print("Unable to save game.")
        return False


def valid_state(data):
    """Reject malformed state even when its hash matches."""
    # each check makes sure a value has the right type and a safe range/value 
    if not isinstance(data, dict):
        return False
    if not isinstance(data.get("name"), str):
        return False
    if type(data.get("health")) != int or not 1 <= data["health"] <= 100: # every item must be a real game item
        return False
    if data.get("current_scene") not in list(SCENES):
        return False
    inventory = data.get("inventory")
    if not isinstance(inventory, list):
        return False
    for item in inventory:
        if not isinstance(item, str) or item not in ITEMS:
            return False
    flags = data.get("flags")
    if not isinstance(flags, dict):
        return False
    for flag in ["power", "evidence", "rescued"]:  # all required flags must be True/False
        if type(flags.get(flag)) != bool:
            return False
    return True


def load_game():
    """Load only an intact, valid save; otherwise return None."""
    try:
        blob = json.loads(SAVE_PATH.read_text(encoding="utf-8"))
        data = blob["data"] # recompute the hash and compare it to the stored one to detect changes 
        payload = json.dumps(data, indent=2, sort_keys=True)
        actual = hashlib.sha256(payload.encode("utf-8")).hexdigest()
        if actual != blob["hash"] or not valid_state(data): # check integrity AND validity
            print("WARNING: invalid or tampered save. Starting fresh.")
            return None
        return data
    except (OSError, ValueError, KeyError, TypeError): # missing file, bad JSON, or missing keys 
        print("Save missing or unreadable. Starting fresh.")
        return None
