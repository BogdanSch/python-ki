import loader
from synonymsloader import load_synonyms
from history import History
from item import Item

class Adventure():
    FORCED_CONNECTION: str = "FORCED"
    # Create rooms and items for the game that was specified at the command line
    def __init__(self, filename) -> None:
        self._current_room = loader.load_room_graph(filename)
        self._history = History()
        self._forced_room_description = None
        self._inventory: list[Item] = []

    # Pass along the description of the current room, be it short or long
    def room_description(self) -> str:
        result = []
        if self._forced_room_description is not None:
            result.append(self._forced_room_description)
            result.append("\n")
            self._forced_room_description = None
            
        result.append(self._current_room.description())
        return "".join(result)
        
    def full_room_description(self) -> str:
        return self._current_room.full_description()
        
    def get_inventory_item_names(self) -> list[str]:
        return [item.name for item in self._inventory]
        
    def inventory(self) -> str:
        if len(self._inventory) == 0:
            return "Your inventory is empty"
        return "\n".join([str(item) for item in self._inventory])

    # Move to a different room by changing "current" room, if possible
    def move(self, direction: str) -> bool:
        if self.is_won() or not self._current_room.has_connection(direction):
            return False
            
        self._current_room.set_visited()
        target_room = self._current_room.get_connection(direction, self.get_inventory_item_names())
        if not target_room:
            return False
        
        self._history.push(self._current_room)

        while target_room.has_connection(self.FORCED_CONNECTION):
            target_room.set_visited()
            self._forced_room_description = target_room.description()
            target_room = target_room.get_connection(self.FORCED_CONNECTION, self.get_inventory_item_names())
            
        self._current_room = target_room
        return True
    
    def back(self) -> None:
        previous_room = self._history.pop()
        
        if previous_room is None:
            return
        self._current_room = previous_room
        
    def take(self, item_name: str) -> bool:
        target_item = self._current_room.take_item(item_name)
        if target_item:
            self._inventory.append(target_item)
        
        return target_item is not None
            
    def drop(self, item_name: str) -> bool:
        target_index = -1
        for i in range(len(self._inventory)):
            if self._inventory[i].name == item_name:
                target_index = i
                break
        
        if target_index == -1:
            return False
            
        target_item = self._inventory.pop(target_index)
        self._current_room.add_item(target_item)
        
        return True
        
    def is_won(self) -> bool:
        return self._current_room.is_closed_connection()
        
def parse_tool_name(command: str) -> list[str]:
    return command.split()[1]
    
def load_synonyms(path: str = "data/Synonyms.dat") -> dict[str, str]:
    synonyms: dict[str, str] = dict()
    with open(path) as f:
        for line in f.readlines():
            data = line.split("=")
            synonyms[data[0].strip()] = data[1].strip()
            
    return synonyms

if __name__ == "__main__":
    from sys import argv

    # Check command line arguments
    if len(argv) not in [1,2]:
        print("Usage: python3 adventure.py [name]")
        exit(1)

    # Load the requested game or else Tiny
    print("Loading...")
    if len(argv) == 2:
        game_name = argv[1]
    elif len(argv) == 1:
        game_name = "Tiny"
    filename = f"data/{game_name}Adv.dat"

    # Create game
    adventure = Adventure(filename)
    synonyms = load_synonyms()
    # Welcome user
    print("Welcome to Adventure.\n")
    # Print very first room description
    print(adventure.room_description())

    # Prompt the user for commands until they type QUIT
    while not adventure.is_won():
        # Prompt, converting all input to upper case
        command = input("> ").strip().upper()
        command_synonym = synonyms.get(command, None)
        if command_synonym is not None:
            command = command_synonym
        
        match command:
            case "QUIT":
                break
            case "BACK":
                adventure.back()
                print(adventure.room_description())
            case "HELP":
                print("""You can move by typing directions such as EAST/WEST/IN/OUT
QUIT quits the game.
HELP prints instructions for the game.
LOOK lists the complete description of the room and its contents.
INVENTORY lists all items in your inventory.""")
            case "LOOK":
                print(adventure.full_room_description())
            case "INVENTORY":
                print(adventure.inventory())
            case _:
                if "TAKE" in command:
                    tool_name = parse_tool_name(command)
                    tool_taken = adventure.take(tool_name)
                    print(f"{tool_name} taken." if tool_taken else "No such item.")
                elif "DROP" in command:
                    tool_name = parse_tool_name(command)
                    tool_dropped = adventure.drop(tool_name)
                    print(f"{tool_name} dropped." if tool_dropped else "No such item.")
                else:
                    is_successful = adventure.move(command)
                    if is_successful:
                        print(adventure.room_description())
                    else:
                        print("Invalid command.")
