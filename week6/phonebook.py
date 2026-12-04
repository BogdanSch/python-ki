class Phonebook:
    def __init__(self, contact_list: dict | None = None) -> None:
        self._contacts = contact_list if contact_list != None else dict()
        
    