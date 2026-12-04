class Phonebook:
    def __init__(self, contact_list: dict[str, str] | None = None) -> None:
        self._contacts = contact_list.copy() if contact_list != None else dict()
        
    def add_contact(name: str, number: str) -> None:
        if name in self._contacts:
            raise KeyError(f"duplicate key")
        self._contacts[name] = number
        
    def get_number(name) -> str | None:
        return ()