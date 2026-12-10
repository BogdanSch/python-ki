from room import Room

class History:
    def __init__(self):
        self._history: list[Room] = []
        
    def push(self, room: Room) -> None:
        self._history.insert(0, room)
        
    def pop(self) -> Room:
        return 