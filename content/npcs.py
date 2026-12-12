# Import the inventory helper used to give items without adding duplicates.
from systems.inventory import add_item


def talk_to_guard(state):
    """Give the agent clearance for Gate A."""
    print('Officer Hayes: "Take my Level 3 keycard. Gate A is still operational. Do not trust the elevator."')
    # The keycard allows the player to choose emergency extraction at Gate A.
    add_item(state.player, "Level 3 keycard")


def talk_to_engineer(state):
    """Provide power and the manual containment reset clue."""
    print('Dr. Sato: "ECHO changes the digital logs. My paper reset code is 3142. Restore the terminal with this power cell."')
    # Add the reset-code clue to the inventory for the containment challenge.
    add_item(state.player, "containment code")
    # Only offer a backup power cell while terminal power is off.
    if not state.flags["power"]:
        add_item(state.player, "backup power cell")


def talk_to_medic(state):
    """Give medical supplies and explain the anomaly's behavior."""
    print('Medic Alvarez: "The Watcher moves in darkness. The researcher needs help. Stay in the continuously lit corridor."')
    # The player can use the medkit later to restore up to 30 health.
    add_item(state.player, "medkit")


def talk_to_pilot(state):
    """Explain extraction and containment objectives."""
    # Explain extraction objectives; the game engine checks which endings are available.
    print('MTF Commander Vale: "Gate A is open for cleared personnel. Bring the researcher or confirm containment before we seal the site."')
