from security.security import ask_int
 # Validates inpute is a whole number in range 

def terminal_challenge(state):
    """Reset the containment network."""
    if state.flags["evidence"]: # already solved, exit early
        print("ECHO is already contained.")
        return True
    if not state.flags["power"]: # terminal needs power first
        print("The terminal is offline. Use a backup power cell here.")
        return False
    if "containment code" in state.player.inventory: # hint if item collected
        print("Your paper containment code reads 3142.")
    answer = ask_int("Enter the four-digit containment reset code: ", 1000, 9999)
    if answer == 3142: # hardcoded code ( ok for a game , not for real systems)e
        state.flags["evidence"] = True
        print("RESET ACCEPTED. ECHO isolated. Containment restored.")
        return True
    print("RESET DENIED. An anomalous electrical surge injures you.")
    state.player.take_damage(20) # penalty for wrong code
    return False


def rescue_challenge(state):
    """Avoid the Watcher and rescue the researcher."""
    if state.flags["rescued"]:
        print("The researcher is already safe.")
        return True
    print("The Watcher moves in darkness. Choose a corridor: 1. Dark passage  2. Continuously lit service corridor  3. Flickering lights")
    answer = ask_int("Route: ", 1, 3)
    if answer == 2: # lit corridor avoids the Watcher
        state.flags["rescued"] = True
        print("You escort the researcher past the Watcher and into safety.")
        return True
    print("The lights fail. The Watcher lunges. You retreat.")
    state.player.take_damage(30) # bigger penalty for the riskier mistake
    return False

