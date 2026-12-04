class Inventory:
    def __init__(self) -> None:
        self._inventory = dict()
        self.

if __name__ == '__main__':
    inv = Inventory()
    inv.add_item("apple", 5)
    inv.add_item("sword")
    inv.remove_item("apple", 2)
    
    print(inv.get_quantity("apple"))   # -> 3
    print(inv.list_items(sorted=True))
    print("sword" in inv)     