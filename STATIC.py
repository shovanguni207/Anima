import json
import os

def create_character():
    print("\n--- Create Character ---")
    
    # Core Unit
    name = input("Name: ")
    description = input("Description: ")
    traits = input("Traits (comma separated): ")
    
    # Memory Unit
    memories = []

    character = {
        "static_block": {
            "core_unit": {
                "name": name,
                "description": description,
                "traits": traits.split(",")
            },
            "memory_unit": {
                "memories": memories
            }
        }
    }
    
    save_character(character)
    return character

def save_character(character):
    name = character["static_block"]["core_unit"]["name"]
    filename = f"{name}.json"
    with open(filename, "w") as f:
        json.dump(character, f, indent=4)
    print(f"\nCharacter saved as {filename}")

def load_character():
    name = input("\nEnter character name to load: ")
    filename = f"{name}.json"
    
    if not os.path.exists(filename):
        print("Character not found.")
        return None
        
    with open(filename, "r") as f:
        character = json.load(f)
    print("\nCharacter loaded:")
    print(json.dumps(character, indent=4))
    return character

def add_memory(character):
    memory = input("\nEnter memory to add: ")
    character["static_block"]["memory_unit"]["memories"].append(memory)
    save_character(character)
    print("Memory added and saved.")

def main():
    while True:
        print("\n1. Create character")
        print("2. Load character")
        print("3. Quit")
        choice = input("Choice: ")
        
        if choice == "1":
            character = create_character()
        elif choice == "2":
            character = load_character()
            if character:
                add = input("\nAdd a memory? (y/n): ")
                if add == "y":
                    add_memory(character)
        elif choice == "3":
            break

main()