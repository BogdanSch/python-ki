class Inventory:
    DEFAULT_LIMIT = 20
    
    def __init__(self) -> None:
        self._inventory: dict[str, int] = dict()
        self._limit = Inventory.DEFAULT_LIMIT
        
    def count_total_items(self) -> int:
        """
        >>> inv = Inventory()
        >>> inv.count_total_items()
        0
        >>> inv = Inventory()
        >>> inv.add_item("apple", 3)
        >>> inv.add_item("sword", 2)
        >>> inv.count_total_items()
        5
        """
        count = 0
        
        for value in self._inventory.values():
            count += value
        
        return count
        
    def reached_limit(self, new_value: int) -> bool:
        """
        >>> inv = Inventory()
        >>> inv.set_limit(20)
        >>> inv.reached_limit(10)
        False
        >>> inv = Inventory()
        >>> inv.reached_limit(25)
        True
        """
        return new_value > self._limit
        
    def add_item(self, name: str, amount: int = 1) -> None:
        """
        >>> inv = Inventory()
        >>> inv.add_item("apple", 5)
        >>> inv.get_quantity("apple")
        5
        >>> inv = Inventory()
        >>> inv.add_item("sword")
        >>> inv.get_quantity("sword")
        1
        """
        if self.reached_limit(self.count_total_items() + amount) or amount < 0:
            return
        
        self._inventory.setdefault(name, 0)
        self._inventory[name] += amount
        
    def remove_item(self, name: str, amount: int = 1) -> None:
        """
        >>> inv = Inventory()
        >>> inv.add_item("apple", 5)
        >>> inv.remove_item("apple", 2)
        >>> inv.get_quantity("apple")
        3
        >>> inv.remove_item("apple", 10)
        >>> inv.get_quantity("apple")
        0
        """
        if amount <= 0 or name not in self: 
            return
        
        new_value = self._inventory[name] - amount
        if new_value > 0:
            self._inventory[name] = new_value
        else:
            self._inventory.pop(name)
            
    def get_quantity(self, name: str) -> int:
        """
        >>> inv = Inventory()
        >>> inv.add_item("apple", 5)
        >>> inv.get_quantity("apple")
        5
        >>> inv.get_quantity("banana")
        0
        """
        return int(self._inventory.get(name, 0))
    
    def list_items(self, sorted: bool = False) -> list[tuple[str, int]]:
        """
        >>> inv = Inventory()
        >>> inv.add_item("apple", 2)
        >>> inv.add_item("banana", 3)
        >>> inv.list_items(sorted=True)
        [('apple', 2), ('banana', 3)]
        """
        result = [(key, value) for key, value in self._inventory.items()]
        if sorted:
            result.sort(key=lambda x: x[0])
            
        return result
    
    def set_limit(self, value: int) -> None:
        """
        >>> inv = Inventory()
        >>> inv.set_limit(50)
        >>> inv._limit
        50
        >>> inv.set_limit(10)
        >>> inv._limit
        10
        """
        self._limit = value
    
    def find_by_min_quantity(self, min_value: int) -> list[str]:
        """
        >>> inv = Inventory()
        >>> inv.add_item("apple", 5)
        >>> inv.add_item("banana", 2)
        >>> inv.add_item("mango", 1)
        >>> inv.find_by_min_quantity(2)
        ['apple', 'banana']
        >>> inv.find_by_min_quantity(10)
        []
        """
        return [key for key, value in self._inventory.items() if value >= min_value]
    
    def __contains__(self, name: str) -> bool:
        """
        >>> inv = Inventory()
        >>> inv.add_item("apple")
        >>> "apple" in inv
        True
        >>> "banana" in inv
        False
        """
        return name in self._inventory
        
    def __len__(self) -> int:
        """
        >>> inv = Inventory()
        >>> len(inv)
        0
        >>> inv.add_item("apple")
        >>> inv.add_item("banana")
        >>> len(inv)
        2
        """
        return len(self._inventory.keys())

if __name__ == '__main__':
    print(Inventory.DEFAULT_LIMIT)
    inv = Inventory()
    inv.add_item("apple", 5)
    inv.add_item("sword")
    inv.remove_item("apple", 2)
    
    print(inv.get_quantity("apple"))   # -> 3
    print(inv.list_items(sorted=True))
    print("sword" in inv)     