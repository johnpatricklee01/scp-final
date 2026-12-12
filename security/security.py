def ask_choice(prompt, valid):
    """Repeat until a valid choice is entered."""
    while True: # keep asking until we get an allowed answer
        answer = input(prompt).strip().lower() # remove extra spaces an ignore capitalization
        if answer in valid: # whitelist : only accept answers from the allowed set
            return answer
        print(f"Invalid choice. Try one of: {', '.join(sorted(valid))}")


def ask_int(prompt, lo, hi):
    """Repeat until an integer in the allowed range is entered."""
    while True:
        try:
            value = int(input(prompt)) # raises ValueError if the text isn't a whole number
            if lo <= value <= hi: # range check : must be between lo and hi ( inclusive) 
                return value
            print(f"Number must be between {lo} and {hi}.")
        except ValueError: # bad input ( letters, decimals, empty) is handled instead of crashing
            print("Please type a whole number.")
