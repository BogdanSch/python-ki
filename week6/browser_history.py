class BrowserHistory:
    def __init__(self) -> None:
        self._history: list[str] = []
        self._current_index = -1
        
    def visit(self, url: str) -> None:
        """
        >>> h = BrowserHistory()
        >>> h.visit("google.com")
        >>> h.current()
        'google.com'
        >>> h.visit("github.com")
        >>> h.current()
        'github.com'
        """
        if (self._current_index != -1 and 
            self._current_index != len(self._history) - 1):
            self._history = self._history[:self._current_index + 1]
        
        self._history.append(url)
        self._current_index = len(self._history) - 1
        
    def back(self) -> str:
        """
        >>> h = BrowserHistory()
        >>> h.visit("google.com")
        >>> h.visit("github.com")
        >>> h.back()
        'google.com'
        >>> h.back()
        'google.com'
        >>> h.clear()
        >>> h.back()
        Traceback (most recent call last):
        ...
        IndexError: Index out of range
        """
        if len(self._history) == 0:
            raise IndexError("History is empty")
    
        if self._current_index > 0:
            self._current_index -= 1
        return self._history[self._current_index]
        
    def forward(self) -> str:
        """
        >>> h = BrowserHistory()
        >>> h.visit("google.com")
        >>> h.visit("github.com")
        >>> h.back()
        'google.com'
        >>> h.forward()
        'github.com'
        >>> h.forward()
        'github.com'
        >>> h.clear()
        >>> h.forward()
        Traceback (most recent call last):
        ...
        IndexError: Index out of range
        """
        if len(self._history) == 0:
            raise IndexError("Index out of range")

        if self._current_index < len(self._history) - 1:
            self._current_index += 1
    
        return self._history[self._current_index]

    def current(self) -> str | None:
        """
        >>> h = BrowserHistory()
        >>> h.visit("youtube.com")
        >>> h.current()
        'youtube.com'
        >>> h.visit("xbox.com")
        >>> h.current()
        'xbox.com'
        """
        if len(self._history) == 0:
            return None
        return self._history[self._current_index]
    
    def find(self, text: str) -> list[str]:
        """
        >>> h = BrowserHistory()
        >>> h.visit("google.com")
        >>> h.visit("github.com")
        >>> h.find("goo")
        ['google.com']
        >>> h.find("COM")
        ['google.com', 'github.com']
        """
        processed_text = text.lower()
        return [url for url in self._history if processed_text in url.lower()]

    def clear(self) -> None:
        """
        >>> h = BrowserHistory()
        >>> h.visit("google.com")
        >>> h.clear()
        >>> h.current() is None
        True
        >>> h = BrowserHistory()
        >>> h.visit("google.com")
        >>> h.visit("github.com")
        >>> h.clear()
        >>> len(h._history)
        0
        """
        self._history.clear()
        self._current_index = -1
        