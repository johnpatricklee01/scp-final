# Items have specific purposes in the story.
ITEMS = {"Level 3 keycard": "Grants clearance to exit through Gate A.", "containment code": "Provides the manual containment reset code.",
         "medkit": "Restores up to 30 health (single use).", "backup power cell": "Restores containment terminal power."}


def add_item(player, item):
    """Add an item only if the player does not already have it."""
    if item not in player.inventory: # prevents duplicate items
        player.inventory.append(item)
        print(f"Received: {item}")


def remove_item(player, item):
    """Remove an item if present."""
    if item in player.inventory:
        player.inventory.remove(item)


def use_item(state, item):
    """Apply an inventory item's effect when appropriate."""
    player = state.player
    if item not in player.inventory: # check first so remove() doesn't raise an error
        print("You do not have that item.")
    elif item == "medkit":
        if player.health == 100: # don't wsate the medkit at full health
            print("Your health is already full.")
        else:
            player.health = min(100, player.health + 30) # heal 30, capped at 100
            remove_item(player, item) # single use
            print(f"Health is now {player.health}.")
    elif item == "backup power cell" and state.current_scene == "control": # only works in the contorl room
        state.flags["power"] = True 
        remove_item(player, item)
        print("Containment terminal online.")
    else:
        print(ITEMS[item]) # other items just show their description
