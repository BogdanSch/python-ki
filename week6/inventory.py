class Inventory:
    DEFAULT_LIMIT = 20
    def __init__(self) -> None:
        self._inventory = dict()
        self._limit = DEFAULT_LIMIT
        
    def add_item(self, name, amount=1):
    def remove_item(self, name, amount=1):
    def get_quantity(self, name):
    def list_items(self, sorted=False):
    def set_limit(self):
    def find_by_min_quantity(self):
    
    def __contains__(self, name: str) -> bool:
        return self._inventory.get(name, None) != None  
        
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