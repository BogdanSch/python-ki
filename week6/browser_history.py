class BrowserHistory:
    def __init__(self) -> None:
        self._history = []
        self._current_index = -1
        
    def visit(self, url: str) -> None:
        if self._current_index != -1 and 
            self._current_index != len(self._history) - 1:
            self._history = self._history[:self._current_index + 1]
        
        self._history.append(url)
        self._current_index = len(_history) - 1
        
    def back(self) -> None:
        if self._current_index == 0:
            return

        self._current_index -= self._current_index - 1 if self._current_index != 0 else 0
    