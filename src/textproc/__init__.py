"""textproc — пакет для обработки текстовых данных (Closure_1)."""

__version__ = "1.0.0"

from .analyzers import TextAnalyzer
from .pipeline import TextProcessor
from .logger import setup_logging

__all__ = ["TextAnalyzer", "TextProcessor", "setup_logging", "__version__"]
