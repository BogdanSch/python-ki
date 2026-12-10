from room import Room

def load_room_graph() -> 'Room':
    rooms: dict[int, 'Room'] = dict()
    with open("data/TinyAdv.dat") as f:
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
            source_room = rooms[connections_data[0]]
            
            for i in range(1, len(connections_data)):
                current_data = connections_data[i].strip()
                if connections_data[i].isalpha():
                    destination_room = rooms[connections_data[i]]
                elif connections_data[i].isdigit():
                    source_room.add_connection(connections_data[i], destination_room)
    
    return rooms[1]

if __name__ == '__main__':
    graph = load_room_graph()
    print(graph)
