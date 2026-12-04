class Phonebook:
    def __init__(self, contact_list: dict[str, ] | None = None) -> None:
        self._contacts = contact_list.copy() if contact_list != None else dict()
        
    