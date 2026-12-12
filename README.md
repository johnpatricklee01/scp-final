# SCP: Protocol Zero

An SCP Foundation textbased adventure for CYSE 130, Fall 2026. 

# NOTICE - We were unable to establish contact with the remaining assigned group members when work began. This submission includes contributions from the three students listed below. Check Canvas Group 3 page for proof of lack of communication

## Team members
- Jack Lee
- Nathaniel Figueroa
- Andrew Li

## Run
Python 3, no external dependencies. From this folder run `python main.py` (or `python3 main.py`). Choose new or load. Numbered menus let you move, talk, inspect inventory, use items, attempt local actions, save, or quit.

## Player Customization
Starting a new game allows players to choose their own name. Blank names are rejected, and the
player is prompted again until a valid name is entered.

## Starting Player Stats
- Health: 100 HP
- Inventory: Empty
- Starting location: Security Checkpoint
- Objective flags: All incomplete

## Required content checklist

### Paths and endings
- Protocol Black: acquire Level 3 keycard, reach Gate A, choose emergency extraction.
- Secure, Contain, Protect: obtain power cell and paper reset code from Dr. Sato, use cell in control sector, enter 3142, confirm containment at Gate A.
- No One Left Behind: speak to Medic Alvarez, choose continuously lit corridor (2), extract researcher at Gate A.
- Lost Contact: optional failure ending when health reaches zero.

### Locations and NPCs
- Security Checkpoint: Officer Hayes provides clearance.
- Heavy Containment Control Sector: Dr. Sato provides power and reset code.
- Medical Wing: Medic Alvarez provides medkit and Watcher clue.
- Gate A: MTF Commander Vale explains the extraction options.

### Items
- Level 3 keycard: enables emergency extraction.
- Containment code: reveals reset code.
- Backup power cell: restores terminal power; consumed on use.
- Medkit: heals up to 30 health; consumed on use.

### Challenges
- ECHO terminal: enter correct reset code after restoring power; wrong code costs 20 health.
- Watcher corridor: choose continuously lit route; wrong route costs 30 health.

### Cyber Pack
Input validation repeats invalid prompts. JSON save/load uses SHA-256 over consistently serialized data to detect changes. Missing, malformed, or altered saves are rejected. This is an integrity demonstration, not authentication; a person who changes both data and hash can bypass it.

### Modules
`engine/` game loop and Player/GameState; `content/` story and NPCs; `systems/` inventory and challenges; `security/` validation and save/load.

