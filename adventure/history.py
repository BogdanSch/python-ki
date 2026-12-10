from room import Room

class History:
    def __init__(self):
        self._history: list[Room] = []
        
    def push(self, room: Room) -> None:
        self._history.append(room)
        
    def pop(self) -> Room:
        if len(self._history) == 0:
            return None
        return self._history.pop()