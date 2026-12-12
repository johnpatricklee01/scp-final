# Location dictionaries and ending descriptions.
# Each scene stores the title, description, and destinations shown in the game menu.
SCENES = {
    # Starting area where Officer Hayes can give the player a keycard.
    "lobby": {"title": "Site-47 | Security Checkpoint", "description": "Red alarms pulse. The Foundation has declared a site-wide containment emergency. Something knocks from inside the sealed elevator.", "exits": ["control", "infirmary", "hangar"]},
    # Control sector where the player can restore power and attempt the containment reset.
    "control": {"title": "Heavy Containment | Control Sector", "description": "The terminals repeat the same impossible timestamp. Anomaly ECHO has corrupted the containment network. A manual reset may seal its chamber.", "exits": ["lobby", "infirmary", "hangar"]},
    # Medical wing where the player can obtain a medkit and attempt the rescue challenge.
    "infirmary": {"title": "Light Containment | Medical Wing", "description": "A researcher is trapped beyond a corridor where an anomaly called the Watcher moves whenever the lights go out.", "exits": ["lobby", "control", "hangar"]},
    # Extraction area where the player can choose an ending.
    "hangar": {"title": "Surface Access | Gate A", "description": "An MTF extraction team waits behind the blast doors. The commander demands a decision before the site is sealed.", "exits": ["lobby", "control", "infirmary"]}
}
# Store the successful ending messages; the game engine checks their requirements.
ENDINGS = {
    # Emergency extraction requires the Level 3 keycard.
    "escape": "ENDING A - PROTOCOL BLACK: You escape through Gate A. Site-47 is sealed with its anomalies still inside.",
    # Containment ending requires the evidence flag from the terminal challenge.
    "evidence": "ENDING B - SECURE, CONTAIN, PROTECT: Your reset isolates ECHO. The Foundation regains control and the breach is contained.",
    # Researcher extraction requires the rescued flag.
    "rescue": "ENDING C - NO ONE LEFT BEHIND: The researcher reaches Gate A alive. The MTF escorts you both to safety."
}
