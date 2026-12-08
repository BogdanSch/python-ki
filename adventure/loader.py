from room import Room

def load_room_graph():
    rooms: dict[str, 'Room'] = dict()
    with open("TinyAdv.dat") as f:
        for i in range(2):
            line = f.readline()
            if line == "\n":
                break
            
            room_data = line.split("\t")
            print(line)

    