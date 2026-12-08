from room import Room

def load_room_graph():
    with open("TinyAdv.dat") as f:
        for i in range(2):
            line = f.readline()
            if line == "\n":
                break
            
            line.split("\t")
            print(line)

    