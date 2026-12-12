# Location dictionaries and ending descriptions.

#SCENES: each key is a location name, and its value is another dicitonary
# holding that location's title, description, and exits ( the places the player go next).
# Other files use these keys ( e.g. valid_state checks current_scene against them).
SCENES = {
    "lobby": {"title": "Site-47 | Security Checkpoint", "description": "Red alarms pulse. The Foundation has declared a site-wide containment emergency. Something knocks from inside the sealed elevator.", "exits": ["control", "infirmary", "hangar"]},
    "control": {"title": "Heavy Containment | Control Sector", "description": "The terminals repeat the same impossible timestamp. Anomaly ECHO has corrupted the containment network. A manual reset may seal its chamber.", "exits": ["lobby", "infirmary", "hangar"]},
    "infirmary": {"title": "Light Containment | Medical Wing", "description": "A researcher is trapped beyond a corridor where an anomaly called the Watcher moves whenever the lights go out.", "exits": ["lobby", "control", "hangar"]},
    "hangar": {"title": "Surface Access | Gate A", "description": "An MTF extraction team waits behind the blast doors. The commander demands a decision before the site is sealed.", "exits": ["lobby", "control", "infirmary"]}
}
# ENDINGS : the final text shown for each possible outcome.
#The keys match the player's goals: escape,e contain ECHO ( evidence ), or rescue the researcher.
ENDINGS = {
    "escape": "ENDING A - PROTOCOL BLACK: You escape through Gate A. Site-47 is sealed with its anomalies still inside.",
    "evidence": "ENDING B - SECURE, CONTAIN, PROTECT: Your reset isolates ECHO. The Foundation regains control and the breach is contained.",
    "rescue": "ENDING C - NO ONE LEFT BEHIND: The researcher reaches Gate A alive. The MTF escorts you both to safety."
}
