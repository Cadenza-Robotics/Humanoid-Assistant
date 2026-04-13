import re

class NlpParser:
    def __init__(self):
        # Define a simple mapping from natural language phrases to Cadenza G1 actions
        self.action_map = {
            "stand": ("stand", {}),
            "walk forward": ("walk_forward", {"speed": 0.3, "distance_m": 1.0}),
            "crouch": ("crouch", {}),
            "lift left hand": ("lift_left_hand", {}),
            "shake hand": ("shake_hand", {"speed": 0.4}),
            "sit": ("sit", {}),
            "turn left": ("turn_left", {"speed": 0.3}),
            "turn right": ("turn_right", {"speed": 0.3}),
        }

    def parse_command(self, command_text):
        command_text = command_text.lower()
        actions = []

        # Simple rule-based parsing
        for phrase, action_tuple in self.action_map.items():
            if phrase in command_text:
                actions.append(action_tuple)
                # For simplicity, we'll execute the first matched action.
                # A more advanced parser would handle sequences and conflicts.
                return actions

        # Handle commands with parameters (e.g., "walk forward 2 meters")
        match = re.search(r"walk forward (\d+\.?\d*) meters", command_text)
        if match:
            distance = float(match.group(1))
            actions.append(("walk_forward", {"speed": 0.3, "distance_m": distance}))
            return actions

        print(f"Could not parse command: {command_text}")
        return []

if __name__ == "__main__":
    parser = NlpParser()
    test_commands = [
        "stand up",
        "walk forward 2.5 meters",
        "crouch down",
        "lift your left hand",
        "shake my hand",
        "sit down",
        "turn left",
        "turn right",
        "do nothing"
    ]

    for cmd in test_commands:
        print(f"Parsing: \"{cmd}\"")
        parsed_actions = parser.parse_command(cmd)
        print(f"  -> {parsed_actions}")
