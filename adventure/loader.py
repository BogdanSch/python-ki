from room import Room

def load_room_graph():
    rooms: dict[str, 'Room'] = dict()
    with open("TinyAdv.dat") as f:
        while True:
            line = f.readline()
            if line == "\n":
                break
            
            room_data = line.split("\t")
            room_id = int(room_data[0])
            rooms[int(room_data[0])] = Room()

    