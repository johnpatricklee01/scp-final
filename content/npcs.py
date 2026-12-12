from systems.inventory import add_item # adds an item to the player's inventory ( no duplication)


def talk_to_guard(state):
    """Give the agent clearance for Gate A."""
    print('Officer Hayes: "Take my Level 3 keycard. Gate A is still operational. Do not trust the elevator."')
    add_item(state.player, "Level 3 keycard") # keycard is needed to exit through Gate A 


def talk_to_engineer(state):
    """Provide power and the manual containment reset clue."""
    print('Dr. Sato: "ECHO changes the digital logs. My paper reset code is 3142. Restore the terminal with this power cell."')
    add_item(state.player, "containment code") # gives the player the reset code clue 
    if not state.flags["power"]: # only give the power cell if the terminal is still offline
        add_item(state.player, "backup power cell")


def talk_to_medic(state):
    """Give medical supplies and explain the anomaly's behavior."""
    print('Medic Alvarez: "The Watcher moves in darkness. The researcher needs help. Stay in the continuously lit corridor."')
    add_item(state.player, "medkit") # medkit restores health; also a hint for rescue_challenge

def talk_to_pilot(state):
    """Explain extraction and containment objectives."""
    #this NPC only gives information and doens't change the game state
    print('MTF Commander Vale: "Gate A is open for cleared personnel. Bring the researcher or confirm containment before we seal the site."')
