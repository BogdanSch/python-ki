import random

class VocabularyTrainer:
    def __init__(self) -> None:
        self._dictionary: dict[str, set[str]] = dict()
        
    def add_word(self, word: str, translation: str) -> None:
        """
        >>> vt = VocabularyTrainer()
        >>> vt.add_word("house", "huis")
        >>> vt.get_translation("house")
        ['huis']
        >>> vt.add_word("house", "woning")
        >>> vt.add_word("house", "huis")
        >>> vt.get_translation("house")
        ['huis', 'woning']
        """
        self._dictionary.setdefault(word, set()).add(translation)
        
    def remove_word(self, word: str) -> None:
        """
        >>> vt = VocabularyTrainer()
        >>> vt.add_word("house", "huis")
        >>> vt.remove_word("house")
        >>> vt.list_words()
        []
        >>> vt = VocabularyTrainer()
        >>> vt.remove_word("unknown")
        >>> vt.list_words()
        []
        """
        self._dictionary.pop(word, None)
        
    def get_translation(self, word: str) -> list[str]:
        """
        >>> vt = VocabularyTrainer()
        >>> vt.add_word("house", "huis")
        >>> vt.get_translation("house")
        ['huis']
    
        >>> vt = VocabularyTrainer()
        >>> vt.add_word("house", "huis")
        >>> vt.add_word("house", "woning")
        >>> vt.get_translation("house")
        ['huis', 'woning']
        """
        if word not in self._dictionary:
            raise KeyError("The word is not defined")
            
        return self._dictionary[word]
        
    def list_words(self) -> list[str]:
        return [key for key in self._dictionary.keys()]
        
    def train(self, n_questions: int = 5) -> None:
        words = self.list_words()
        if len(words) == 0:
            return
        
        score = 0
        for i in range(n_questions):
            choice = random.choice(words)
            
            print(choice)
            user_translation = input("Translation: ").lower()
            translations = self.get_translation(choice)
            
            if user_translation in translations:
                score += 1
                print(f"Correct! It is indeed {user_translation}")
            else:
                print(f"Incorrect! It is {",".join(translations)}")
                
        print(f"Well done! Your score = {score}")
                
        
        