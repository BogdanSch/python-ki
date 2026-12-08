class Inventory:
    DEFAULT_LIMIT = 20
    def __init__(self) -> None:
        self._inventory = dict()
        self._limit = Inventory.DEFAULT_LIMIT
        
    def count_total_items(self) -> int:
        count = 0
        
        for value in self._inventory.values():
            count += value
        
        return count
        
    def reached_limit(self, new_value: int) -> bool:
        return new_value > self._limit
        
    def add_item(self, name: str, amount: int = 1) -> None:
        if self.reached_limit(self.count_total_items() + amount) or amount < 0:
            return
        
        self._inventory.setdefault(name, 0)
        self._inventory[name] += amount
        
        # remove_item(name, amount=1): verwijdert een hoeveelheid; bedenk hoe je negatieve hoeveelheden voorkomt
    def remove_item(self, name: str, amount: int = 1) -> None:
        if amount <= 0: 
            return
        if name not in self._inventory:
            return
        new_value = self._inventory[name] - amount
        if new_value > 0:
            self._inventory[name] = new_value
        else:
            self._inventory.pop("model")
        self._inventory[name] = new_value if new_value >= 0 else 0
    
    def get_quantity(self, name: str) -> int:
        return self._inventory.get(name, 0)
    
    def list_items(self, sorted: bool = False) -> list[tuple[str, int]]:
        result = [(key, value) for key, value in self._inventory.items()]
        if sorted:
            result.sort(key=lambda x: x[0])
            
        return result
    
    def set_limit(self, value: int) -> None:
        self._limit = value
    
    def find_by_min_quantity(self, min_value: int) -> list[str]:
        return [key for key, value in self._inventory.items() if value >= min_value]
    
    def __contains__(self, name: str) -> bool:
        return name in self._inventory
        
    def __len__(self) -> int:
        return len(self._inventory.keys())

if __name__ == '__main__':
    inv = Inventory()
    inv.add_item("apple", 5)
    inv.add_item("sword")
    inv.remove_item("apple", 2)
    
    print(inv.get_quantity("apple"))   # -> 3
    print(inv.list_items(sorted=True))
    print("sword" in inv)     