"""Текстовый конвейер."""


import logging
from typing import Callable, Iterator, Sequence


logger = logging.getLogger("textproc")


class TextProcessor:
    """Текстовый конвейер: применяет преобразователи последовательно."""
    def __init__(self, transformers: Sequence[Callable[[str], str]]):
        self._transformers = list(transformers)


    def process(self, text: str):
        for func in self._transformers:
            text = func(text)
            logger.debug("%s -> %r", getattr(func, "__name__", func), text)
        return text


    def __len__(self):
        return len(self._transformers)


    def __iter__(self):
        return iter(self._transformers)