# -*- coding: utf-8 -*-
"""Исправленный скрипт для отладки (ЛР 11, Этап 2). Вариант Closure_1."""

import functools
from typing import Callable, List

TextTransformer = Callable[[str], str]

def create_replacer(old: str, new: str):
    """Заменяет ВСЕ вхождения old на new (исправлено)."""
    def replacer(text: str) -> str:
        return text.replace(old, new)
    replacer.__name__ = f"replacer('{old}' -> '{new}')"
    return replacer

def create_prefix_adder(prefix: str)
    """Добавляет prefix к КАЖДОЙ СТРОКЕ (исправлено)."""
    def prefix_adder(text: str) -> str:
        lines = text.split('\n')
        return '\n'.join(prefix + line for line in lines)
    prefix_adder.__name__ = f"prefix_adder('{prefix}')"
    return prefix_adder

def create_word_filter(min_length: int):
    """Удаляет слова короче min_length; слово длиной ровно min_length остаётся."""
    def word_filter(text: str) -> str:
        words = text.split()
        filtered = [word for word in words if len(word) >= min_length]
        return ' '.join(filtered)
    word_filter.__name__ = f"word_filter(>={min_length})"
    return word_filter

def create_pipeline(funcs: List[TextTransformer]):
    """Применяет преобразователи в правильном порядке."""
    def pipeline(text: str) -> str:
        result = text
        for f in funcs:
            result = f(result)
        return result
    pipeline.__name__ = "pipeline"
    return pipeline

def log_calls(func: Callable):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print(f"[LOG] {func.__name__}(args={args}, kwargs={kwargs})")
        return result
    return wrapper

def count_calls(func: Callable):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        return func(*args, **kwargs)
    wrapper.call_count = 0
    return wrapper

def retry(times: int = 3):
    def decorator(func: Callable):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None
            for attempt in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exception = e
                    print(f"[RETRY] Попытка {attempt + 1}/{times} не удалась: {e}")
            raise last_exception
        return wrapper
    return decorator

class TextAnalyzer:
    """Анализатор текста (исправлены mutable default и __str__)."""

    def __init__(self, text: str, history: List[str] | None = None):
        self._data = text
        self._history = list(history) if history else []

    def __call__(self, transformer: Callable):
        self._data = transformer(self._data)
        name = getattr(transformer, '__name__', str(transformer))
        self._history.append(name)

    def __len__(self):
        return len(self._data)

    def __str__(self):
        return f"TextAnalyzer('{self._data[:50]}', history={self._history})"

    def history(self):
        return list(self._history)

class TextProcessor:
    """Конвейер (исправлен возврат результата)."""

    def __init__(self, transformers: List[TextTransformer]):
        self._transformers = list(transformers)

    def process(self, text: str):
        current = text
        for t in self._transformers:
            name = getattr(t, '__name__', str(t))
            current = t(current)
            print(f"[{name}] длина результата: {len(current)}")
        print(f"[FINAL] Итоговая длина: {len(current)} символов")
        return current

    def __len__(self):
        return len(self._transformers)

    def __iter__(self):
        return iter(self._transformers)

RAW_TEXT = """Python это мощный язык программирования
Python используется для анализа данных и машинного обучения."""

if __name__ == "__main__":
    print("=" * 60)
    print("Тестирование исправленного скрипта (Closure_1)")
    print("=" * 60)

    replacer = create_replacer("Python", "JAVA")
    result = replacer(RAW_TEXT)
    print(f"\nВхождений 'JAVA': {result.count('JAVA')} (ожидаем 2)")

    prefix_adder = create_prefix_adder("» ")
    result = prefix_adder(RAW_TEXT)
    print(f"Префиксов: {result.count('» ')} (ожидаем 2)")

    word_filter = create_word_filter(5)
    test_text = "Я ел кашу утром сегодня"
    print(f"Фильтр: '{word_filter(test_text)}' (слово 'кашу' должно остаться)")

    pipeline = create_pipeline([
        create_replacer("Python", "JAVA"),
        create_prefix_adder("[OK] "),
    ])
    print(f"Конвейер: '{pipeline('Python язык')}' (ожидаем '[OK] JAVA язык')")

    a1 = TextAnalyzer("Первый текст")
    a2 = TextAnalyzer("Второй текст")
    a1(create_replacer("Первый", "ИЗМЕНЁННЫЙ"))
    print(f"История a1: {a1.history()}, a2: {a2.history()} (a2 должна быть [])")

    an = TextAnalyzer(RAW_TEXT)
    print(f"str(analyzer): {an}")

    proc = TextProcessor([create_word_filter(3)])
    res = proc.process(RAW_TEXT)
    print(f"Тип результата process: {type(res).__name__} (ожидаем str)")
