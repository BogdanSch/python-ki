class Room:
    def __init__(self, short_description: str, long_description: str) -> None:
        self.short_description = short_description
        self.long_description = long_description
        self._is_visited = False
        self._connections: dict[str, 'Room'] = dict()
        
    def set_visited(self) -> None:
        self._is_visited = True
        
    def description(self) -> str:
        return self.short_description if self._is_visited else self.long_description
        
    def add_connection(self, direction: str, other: 'Room') -> None:
        self._connections[direction] = target
        
    def has_connection(self, direction: str, other: 'Room') -> bool:
        if direction not in self._connections:
            return False
        returnself._connections[direction] == other
        
    
        