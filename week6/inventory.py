class Inventory:
    DEFAULT_LIMIT = 20
    def __init__(self) -> None:
        self._inventory = dict()
        self._limit = DEFAULT_LIMIT
        
    add_item(name, amount=1)
    remove_item(name, amount=1)
    get_quantity(name)
    list_items(sorted=False)
    set_limit()
    find_by_min_quantity()
    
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