class Phonebook:
    def __init__(self, contact_list: dict[str, str] | None = None) -> None:
        self._contacts = contact_list.copy() if contact_list != None else dict()
        
    def add_contact(self, name: str, number: str) -> None:
        """
        >>> pb = Phonebook()
        >>> pb.add_contact("Alice", "123")
        >>> pb.get_number("Alice")
        '123'
        >>> pb = Phonebook()
        >>> pb.add_contact("Bob", "456")
        >>> pb.count_contacts()
        1
        >>> pb.add_contact("Bob", "965")
        Traceback (most recent call last):
        ...
        KeyError: 'duplicate key'
        """
        if name in self._contacts:
            raise KeyError(f"duplicate key")
        self._contacts[name] = number
        
    def get_number(self, name: str) -> str | None:
        """
        >>> pb = Phonebook({"Alice": "123"})
        >>> pb.get_number("Alice")
        '123'
        >>> pb = Phonebook()
        >>> pb.get_number("Bob") is None
        True
        """
        return self._contacts.get(name, None)
        
    def remove_contact(self, name: str) -> None:
        """
        >>> pb = Phonebook({"Alice": "123"})
        >>> pb.remove_contact("Alice")
        >>> pb.get_number("Alice") is None
        True
        >>> pb = Phonebook()
        >>> pb.remove_contact("Bob")
        >>> pb.count_contacts()
        0
        """
        self._contacts.pop(name, None)
        
    def update_number(self, name: str, new_number: str) -> None:
        """
        >>> pb = Phonebook({"Alice": "123"})
        >>> pb.update_number("Alice", "456")
        >>> pb.get_number("Alice")
        '456'
        >>> pb = Phonebook()
        >>> pb.update_number("Bob", "999")
        >>> pb.get_number("Bob")
        None
        """
        if name not in self._contacts:
            return
        self._contacts[name] = new_number
        
    def list_contacts(self) -> list[str]:
        """
        >>> pb = Phonebook({"Bob": "1", "Alice": "2"})
        >>> pb.list_contacts()
        ['Alice', 'Bob']
        >>> pb = Phonebook()
        >>> pb.list_contacts()
        []
        """
        names = [key for key in self._contacts.keys()]
        names.sort()
        return names
    
    def search_by_prefix(self, prefix: str) -> list[str]:
        """
        >>> pb = Phonebook({"Alice": "1", "Alex": "2", "Bob": "3"})
        >>> pb.search_by_prefix("Al")
        ['Alice', 'Alex']
        >>> pb.search_by_prefix("Sh")
        []
        """
        names = [key for key in self._contacts.keys() if key.startswith(prefix)]
        return names
        
    def reverse_lookup(self, number: str) -> list[str]:
        """
        >>> pb = Phonebook({"Alice": "123", "Bob": "123", "Bohdan": "456"})
        >>> pb.reverse_lookup("123")
        ['Alice', 'Bob']
        >>> pb.reverse_lookup("999")
        []
        """
        names = [key for key, value in self._contacts.items() if value == number]
        return names
    
    def count_contacts(self) -> int:
        """
        >>> pb = Phonebook()
        >>> pb.count_contacts()
        0
        >>> pb = Phonebook({"Alice": "123", "Bob": "456"})
        >>> pb.count_contacts()
        2
        """
        return len(self._contacts.keys())
        
    def to_dict(self) -> dict[str, str]:
        """
        >>> pb = Phonebook({"Alice": "123"})
        >>> pb.to_dict()
        {'Alice': '123'}
        >>> pb = Phonebook()
        >>> pb.to_dict()
        {}
        """
        return self._contacts.copy()
        
    def merge(self, other: 'Phonebook') -> None:
        """
        >>> pb1 = Phonebook({"Alice": "123", "Bob": "456"})
        >>> pb2 = Phonebook({"Bohdan": "789", "Jan": "123"})
        >>> pb1.merge(pb2)
        >>> pb1.count_contacts()
        4
        >>> pb1.get_number("Bohdan")
        '789'
        >>> pb1.get_number("Bohdan")
        '789'
        """
        other_phonebook = other.to_dict()
        
        for name, phone_number in other_phonebook.items():
            self.add_contact(name, phone_number)