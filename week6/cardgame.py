import random

class Card:
    def __init__(self, suit: str, value: str) -> None:
        self.suit = suit
        self.value = value
        
    def description(self) -> str:
        """
        >>> Card("Spades", "A").description()
        'A of Spades'
        >>> Card("Hearts", "10").description()
        '10 of Hearts'
        """
        return f"{self.value} of {self.suit}"

class Deck:
    def __init__(self) -> None:
        self._suits = ['Hearts','Diamonds','Clubs','Spades']
        self._values = ['A','2','3','4','5','6','7','8','9','10','J','Q','K']
        self._cards = [Card(suit, value) for suit in self._suits for value in self._values]
        
    def shuffle(self) -> None:
        """
        >>> deck = Deck()
        >>> len(deck._cards)
        52
    
        >>> deck.shuffle()
        >>> len(deck._cards)
        52
        """
        random.shuffle(self._cards)
        
    def deal(self) -> 'Card':
        """
        >>> deck = Deck()
        >>> card = deck.deal()
        >>> card.description()
        'King of Spades'
        >>> len(deck._cards)
        51
        """
        return self._cards.pop()
        
    def description(self) -> str:
        """
        >>> Deck().description()
        '52 cards in the deck'
        >>> deck = Deck()
        >>> card = deck.deal()
        >>> deck.description()
        '51 cards in the deck'
        """
        return f"{len(self._cards)} cards in the deck"

if __name__ == "__main__":
    deck = Deck()
    deck.shuffle()
    print(deck.description())
    
    card = deck.deal()
    print(deck.description())
    