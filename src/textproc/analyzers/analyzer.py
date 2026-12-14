from typing import Callable, List

class TextAnalyzer:
    def __init__(self, data: str):
        self._data = data
        self._history: List[str] = []

    @property
    def data(self):
        return self._data

    def __call__(self, transformer: Callable[[str], str]):
        self._data = transformer(self._data)
        self._history.append(transformer.__name__)

    def __len__(self):
        return len(self._data)

    def  __str__(self):
        return f"TextAnalyzer('{self._data[:50]}', history={self._history})"

    def history(self):
        return self._history.copy()
    