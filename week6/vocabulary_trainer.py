import random

class VocabularyTrainer:
    def __init__(self) -> None:
        self._dictionary: dict[str, list[str]] = dict()
        
    def add_word(word: str, translation: str) -> None:
        self._dictionary.setdefault([word] = translation
        
    def remove_word(word)