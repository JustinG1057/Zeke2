class Room:
    def __init__(self, name, description):
        self.name = name
        self.description = description
        self.items = {} # Store objects here

class Game:
    def __init__(self):
        # Room Booleans
        self.curtains_open = False
        self.glasses_on = False
        self.current_room = "bedroom"

    def play(self):
        print("--- AWAKENING ---")
        print("You wake up. Everything is a blurry mess. You can't see much.")
        
        while True:
            user_input = input("\n> ").lower().strip()
            
            if user_input in ["quit", "exit", "q"]:
                break
                
            # --- THE COMPREHENSION STEP ---
            # We split the input into a list of words
            words = user_input.split()
            
            # 1. IDENTIFY THE ACTION (VERB)
            action = None
            look_verbs = ["look", "examine", "see", "check", "view", "search"]
            grab_verbs = ["take", "get", "grab", "pick", "wear", "put"]
            use_verbs = ["open", "pull", "push", "interact", "unlock"]
            
            if any(v in words for v in look_verbs): action = "look"
            elif any(v in words for v in grab_verbs): action = "get"
            elif any(v in words for v in use_verbs): action = "use"

            # 2. IDENTIFY THE TARGET (NOUN)
            target = None
            if "room" in words or "around" in words: target = "room"
            elif "curtains" in words or "curtain" in words: target = "curtains"
            elif "glasses" in words or "specs" in words: target = "glasses"
            elif "door" in words: target = "door"

            # 3. EXECUTE THE LOGIC
            result = self.handle_logic(action, target)
            print(result)

    def handle_logic(self, action, target):
        # If we couldn't even find a verb or noun, we fail early
        if not action and not target:
            return "I don't understand that command."
        
        if self.current_room == "bedroom":
            # LOOKING LOGIC
            if action == "look":
                if target == "room":
                    msg = "It's a small room."
                    msg += " You see blurry curtains." if not self.curtains_open else " Sun shines through the curtains."
                    if not self.glasses_on: msg += " You really need your glasses."
                    return msg
                elif target == "glasses":
                    return "They are sitting on the nightstand, glinting slightly."
                elif target == "curtains":
                    return "They are heavy blue curtains."

            # GRABBING/WEARING LOGIC
            if action == "get":
                if target == "glasses":
                    self.glasses_on = True
                    return "You put on your glasses. Everything is sharp now!"
                elif target == "curtains":
                    return "You can't take the curtains. They are attached to the wall."

            # INTERACTING LOGIC
            if action == "use":
                if target == "curtains":
                    self.curtains_open = True
                    return "You pull the curtains open. The room brightens!"
                elif target == "door":
                    return "The door is locked."

        return f"I understood you wanted to {action} the {target}, but you can't do that here."

# Run the game
if __name__ == "__main__":
    Game().play()