# Imports the function to run the game from game engine
from engine.game_engine import run_game


# runs the game only when main.py is directly executed
if __name__ == "__main__":
    try:
        run_game()

# ends program when control c is inputed or when input ends 
    except (EOFError, KeyboardInterrupt):
        print("\nGame closed.")
