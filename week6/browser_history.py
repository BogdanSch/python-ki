class BrowserHistory:
    def __init__(self) -> None:
        self._history = []
        self._current_index = 0
        
    def visit(self, url: str) -> None:
        self._history.append(url)
        if self._current_index != len(self._history) - 1:
            self._history = self._history[:self._current_index + 1]
            
    
    