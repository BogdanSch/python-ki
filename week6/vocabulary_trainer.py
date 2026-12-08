import random

class VocabularyTrainer:
    def __init__(self) -> None:
        self._dictionary: dict[str, list[str]] = dict()
        
    def add_word(word: str, translation: str) -> None:
        self._dictionary.setdefault(word, []).append(translation)
        
    def remove_word(word: str) -> None:
        self._dictionary.pop(word)
        
    def get_translation(word: str) -> list[str]:
        if word not in self._dictionary:
            raise KeyError("The word is not defined")
            
        return self._dictionary[word]
        
    def list_words() :
        
        
    def train(n_questions: int = 5):
        
        
        