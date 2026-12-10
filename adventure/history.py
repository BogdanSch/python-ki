from room import Room

class History:
    def __init__(self):
        self._history: list[Room] = []
        
    def push(self, target: Room)