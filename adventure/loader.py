from room import Room

def load_room_graph(filename: str = "data/TinyAdv.dat") -> Room:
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
                
                if current_data.isalpha():
                    destination = current_data
                elif current_data.isdigit():
                    source_room.add_connection(destination, rooms[int(current_data)])
                    destination = None
        while True:
            line = f.readline()
            if line == "\n":
                break
            
            connections_data = line.split("\t")
            source_room = rooms[int(connections_data[0])]
            
            destination: str | None = None
            for i in range(1, len(connections_data)):
                current_data = connections_data[i].strip()
                
                if current_data.isalpha():
                    destination = current_data
                elif current_data.isdigit():
                    source_room.add_connection(destination, rooms[int(current_data)])
                    destination = None
    
    assert rooms[1].has_connection("WEST")
    assert rooms[2].get_connection("EAST").short_description == "Outside building"
        
    return rooms[1]

if __name__ == '__main__':
    graph = load_room_graph()
    print(graph)
