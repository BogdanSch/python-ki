import random

class VocabularyTrainer:
    def __init__(self) -> None:
        self._dictionary: dict[str, list[str]] = dict()
        
    def add_word(word: str, translation: str) -> None:
        if word in self._dictionary:
            raise ValueError("The word is already defined")
            
        self._dictionary[word] = translation
        
    def remove_word(word)