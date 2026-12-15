from item import Item

Connection = tuple[str | None, 'Room']

class Room:
    def __init__(self, room_id: int, short_description: str, long_description: str) -> None:
        self.id = room_id
        self.short_description = short_description
        self.long_description = long_description
        self._is_visited = False
        self._connections: dict[str, list[Connection]] = dict()
        self._items: list[Item] = []
        
    def set_visited(self) -> None:
        self._is_visited = True
        
    def description(self) -> str:
        if self._is_visited and not self.has_connection("FORCED"):
            return self.short_description
        else:
            return self.full_description()
        
    def full_description(self) -> str:
        result = []
        
        result.append(self.long_description) 
        for item in self._items:
            result.append(str(item))
        
        return "\n".join(result)
    
    # def add_condition(self, item_name: str) -> None:
    #     self._required_item_name = item_name
        
    def _has_condition(self, connection: Connection) -> bool:
        return connection[0] is not None
    
    # def get_condition(self) -> str | None:
    #     return self._required_item_name
        
    def _condition_fulfilled(self, connection: Connection, tools: list[str]) -> bool:
        return self._required_item_name in tools 
        
    def add_connection(self, direction: str, other: 'Room', item_name: str | None = None) -> None:
        self._connections.setdefault(direction, []).append((item_name, other))
        
    def has_connection(self, direction: str) -> bool:
        return direction in self._connections
    
    def get_connection(self, direction: str, tools: list[str]) -> 'Room' | None:
        connections = self._connections.get(direction, None) 
        if connections is None:
            return
        
        for connection in connections:
            if self._has_condition(connection) and connection.condition_fulfilled(tools):
                return connection
        
        for connection in connections:
            if not self._has_condition(connection):
                return connection
    
    def is_closed_connection(self) -> bool:
        return len(self._connections.keys()) == 0
    
    def add_item(self, item: Item) -> None:
        self._items.append(item)
        
    def take_item(self, item_name: str) -> Item | None:
        target_index = -1
        for i in range(len(self._items)):
            if self._items[i].name == item_name:
                target_index = i
                break
        if target_index == -1:
            return
        return self._items.pop(target_index)