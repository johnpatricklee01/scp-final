
# defines player class with name health and an inventory
class Player:

    #initalizes Player starting values 
    def __init__(self, name, health, inventory):
        self.name = name
        #Store the player's current health
        self.health = health
        #Store items collected by the player
        self.inventory = inventory

    # prints players name, health and inventory
    # uses join to better display inventory with commas 
    def display_status(self):
        print(f"Player: {self.name}")
        print(f"Health: {self.health}")
        print(f"Inventory: {', '.join(self.inventory)}")

    # method for subtracting health, prints damage taken and remaning hp
    def take_damage(self, amount):
        self.health -= amount
        print(f"{self.name} takes {amount} damage. Health is now {self.health}.")

# Class to track player, location and progress in the story 
class GameState:

    # creates a new player with default hp and no items
    # sets starting location to lobby and clears objective flags
    def __init__(self):
        #Start the player with 100 health and no items
        self.player = Player("Agent Robin", 100, [])
        self.current_scene = "lobby"
        #All objectives are incomplete at the start
        self.flags = {"power": False, "evidence": False, "rescued": False}

    # collects player information as a dictionary which can be stored as JSON
    def to_dict(self):
        return {"name": self.player.name, "health": self.player.health,
                "inventory": self.player.inventory, "current_scene": self.current_scene,
                "flags": self.flags}

    # restores progress from a save dictionary

    def restore(self, data):

        # recreates the palyer state
        self.player = Player(data["name"], data["health"], data["inventory"])

        # restores location and objective flags
        self.current_scene = data["current_scene"]
        self.flags = data["flags"]
