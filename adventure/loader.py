from room import Room
from item import Item

def load_room_graph(filename: str = "data/CrowtherAdv.dat") -> Room:
    rooms: dict[int, Room] = dict()
    with open(filename) as f:
        while True:
            line = f.readline()
            if line == "\n":
                break
            
            room_data = line.split("\t")
            room_id = int(room_data[0])
            rooms[room_id] = Room(room_id, room_data[1], room_data[2].strip())
        
        while True:
            line = f.readline()
            if line == "\n":
                break
            
            connections_data = line.split("\t")
            source_room = rooms[int(connections_data[0])]
            
            destination: str | None = None
            for i in range(1, len(connections_data)):
                current_data = connections_data[i].strip()
                target_room = None
                
                if "/" in current_data and destination is not None:
                    condition_details = current_data.split("/")
                    condition_room = rooms[int(condition_details[0])]
                    
                    condition_room.add_condition(condition_details[1].strip())
                    target_room = condition_room
                    # source_room.add_connection(destination, condition_room)
                    # destination = None
                elif current_data.isalpha():
                    destination = current_data
                elif current_data.isdigit():
                    target_room = rooms[int(current_data)]
                    # source_room.add_connection(destination, rooms[int(current_data)])
                    # destination = None
                    
                if target_room is not None and destination is not None:
                    source_room.add_connection(destination, rooms[int(current_data)])
                    destination = None
                    
        
        while True:
            line = f.readline()
            if line == "\n" or line == "":
                break
            
            tool_data = line.split("\t")
            if len(tool_data) != 3:
                continue
            
            room_id = int(tool_data[2].strip())
            rooms[room_id].add_item(Item(tool_data[0], tool_data[1]))
    
    assert rooms[1].has_connection("WEST")
    assert rooms[2].get_connection("EAST", []).short_description == "Outside building"
        
    return rooms[1]

if __name__ == '__main__':
    graph = load_room_graph()
    print(graph)
