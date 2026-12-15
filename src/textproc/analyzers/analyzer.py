"""Класс-анализатор текста с историей операций."""


from typing import Callable, List


from ..decorators import log_calls


class TextAnalyzer:
    """Анализатор текста, который хранит данные и применяет преобразователи."""


    def __init__(self, data: str):
        self._data = data
        self._history: List[str] = []


    @property
    def data(self):
        return self._data


    @log_calls
    def __call__(self, transformer: Callable[[str], str]):
        self._data = transformer(self._data)
        self._history.append(transformer.__name__)
        return self


    def __len__(self):
        return len(self._data)


    def __str__(self):
        return f"TextAnalyzer('{self._data[:50]}', history={self._history})"


    def history(self):
        return self._history.copy()