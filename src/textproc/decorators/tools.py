"""Декораторы: логирование, подсчёт вызовов, повтор."""

import functools
import logging
from typing import Callable


logger = logging.getLogger("textproc")


def log_calls(func: Callable):
    """Декоратор, логирующий вызовы функции."""


    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        logger.debug("[LOG] Вызов '%s' args=%r kwargs=%r", func.__name__, args, kwargs)
        result = func(*args, **kwargs)
        logger.debug("[LOG] Результат: %r", result)
        return result
    return wrapper


def count_calls(func: Callable):
    """Декоратор, считающий вызовы функции."""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        return func(*args, **kwargs)
    wrapper.call_count = 0
    return wrapper


def retry(times: int = 3):
    """Декоратор с параметром: число попыток при ошибке."""
    if times < 1:
        raise ValueError("times должен быть >= 1")
    def decorator(func: Callable):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_error = None
            for _ in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception as exc:
                    last_error = exc
            raise last_error
        return wrapper
    return decorator


