import functools
import logging
from typing import Callable

logger = logging.getLogger("textproc")

def log_calls(func: Callable):
    def wrapper(*args, **kwargs):
        logger.info("[LOG] Вызов '%s' с аргументами %r", func.__name__, args)
        result = func(*args, **kwargs)
        logger.info("[LOG]Результат: %r", result)
        return result
    return wrapper

def count_calls(func: Callable):
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        return func(*args, **kwargs)
    wrapper.call_count = 0
    return wrapper


"""Декораторы: логирование, подсчёт вызовов, повтор."""

import functools
import logging
from typing import Callable

logger = logging.getLogger("textproc")

def log_calls(func: Callable) -> Callable:
    """Декоратор, логирующий вызовы функции."""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        logger.info("[LOG] Вызов '%s' с аргументами %r", func.__name__, args)
        result = func(*args, **kwargs)
        logger.info("[LOG] Результат: %r", result)
        return result

    return wrapper

def count_calls(func: Callable) -> Callable:
    """Декоратор, считающий вызовы функции."""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        return func(*args, **kwargs)

    wrapper.call_count = 0
    return wrapper

def retry(times: int = 3):
    if times < 1:
        raise ValueError("times должен быть >= 1")
    def decorator(func: Callable):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception as exc:
                    if attempt == times - 1:
                        raise exc
        return wrapper
    return decorator


