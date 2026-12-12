
# Imports and necessary objects, story data and functions for the game 
from engine.state import GameState
from content.story import SCENES, ENDINGS
from content.npcs import talk_to_guard, talk_to_engineer, talk_to_medic, talk_to_pilot
from systems.inventory import use_item
from systems.challenges import terminal_challenge, rescue_challenge
from security.security import ask_choice, ask_int
from security.save_load import save_game, load_game

# main function to run the menu and handle player choices
def run_game():

    # runs the intro and explains the goals
    print("=" * 54)
    print("SCP FOUNDATION // SITE-47 // PROTOCOL ZERO")
    print("SECURE. CONTAIN. PROTECT.")
    print("ALERT: SITE-WIDE CONTAINMENT BREACH")
    print("Escape, restore containment, or rescue the researcher.")
    print("=" * 54)

    # creates the starting player information and game progress 
    state = GameState()
    data = None

    # keeps asking until a player loads or creates a new game
    if ask_choice("New game or load? (new/load): ", {"new", "load"}) == "load":
        data = load_game()

        # restores starting saving if available, otherwise creates fresh game
    if data is not None:
            state.restore(data)
    else:
            # select a name when starting a fresh game
        while True:
            name = input("Enter your name agent: ").strip()

            #Prevent the player from using a blank name
            if name != "":
                state.player.name = name 
                break

            print("Please enter a name")
        

    # keeps the menu running while player health > 0        
    while state.player.health > 0:
        #Retrieve the information for the current location
        scene = SCENES[state.current_scene]
        print(f"\n{scene['title']}\n{scene['description']}")
        print("1. Move  2. Talk  3. Inventory/status  4. Use item")
        print("5. Local action  6. Save  7. Quit")
        #Check if the player has an empty inventory
        choice = ask_int("Choice: ", 1, 7)

        # displays available movement and updates player location
        if choice == 1:
            for index, destination in enumerate(scene["exits"], 1):
                print(f"{index}. {SCENES[destination]['title']}")
            destination = ask_int("Destination: ", 1, len(scene["exits"]))
            #Subtract 1 since list indexing starts at 0
            state.current_scene = scene["exits"][destination - 1]

        # Talk to NPCS at current location    
        elif choice == 2:
            if state.current_scene == "lobby":
                talk_to_guard(state)
            elif state.current_scene == "control":
                talk_to_engineer(state)
            elif state.current_scene == "infirmary":
                talk_to_medic(state)
            else:
                talk_to_pilot(state)

        # displays player status 
        elif choice == 3:
            state.player.display_status()

        # lets player select and use items from inventory
        elif choice == 4:
            items = state.player.inventory
            #Check if the player has an empty inventory
            if not items:
                print("Inventory is empty.")
            else:
                for index, item in enumerate(items, 1):
                    print(f"{index}. {item}")
                index = ask_int("Item: ", 1, len(items))
                use_item(state, items[index - 1])

        # runs current location challenge or ending selection
        elif choice == 5:
            if state.current_scene == "control":
                terminal_challenge(state)
            elif state.current_scene == "infirmary":
                rescue_challenge(state)
            elif state.current_scene == "lobby":
                print("Speak to Officer Hayes or enter another sector.")
            else:
                print("1. Emergency extraction  2. Confirm containment  3. Extract researcher  4. Cancel")
                ending = ask_int("Evacuation choice: ", 1, 4)
                #Escaping requires a Level 3 keycard
                if ending == 1 and "Level 3 keycard" in state.player.inventory:
                    print(ENDINGS["escape"])
                    return
                #Check if the containment objective is complete
                elif ending == 2 and state.flags["evidence"]:
                    print(ENDINGS["evidence"])
                    return
                #Check if the researcher has been rescued
                elif ending == 3 and state.flags["rescued"]:
                    print(ENDINGS["rescue"])
                    return
                elif ending != 4:
                    print("You have not met the requirements for that route.")

        # save progress as directory
        elif choice == 6:
            save_game(state.to_dict())

        # quit the game
        else:
            print("Game closed.")
            return

    # womp womp you died 
    print(f"ENDING D - LOST CONTACT: Agent {state.player.name} is listed as missing. Site-47 remains under lockdown.")
