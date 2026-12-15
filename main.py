"""CLI-утилита textproc-cli (вариант Closure_1)."""


from __future__ import annotations


import argparse
import logging
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))


from textproc import TextAnalyzer, TextProcessor, setup_logging, __version__
from textproc.factories import (
    create_replacer,
    create_prefix_adder,
    create_word_filter,
)


LOG_PATH = Path("data/app.log")


def load_data(path: Path):
    if not path.exists():
        raise FileNotFoundError(f"Входной файл не найден: {path}")
    if path.is_dir():
        raise IsADirectoryError(f"Путь является папкой, а не файлом: {path}")
    with path.open("r", encoding="utf-8") as file:
        return file.read()


def save_data(path: Path, data: str):
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(data, encoding="utf-8")
    except PermissionError as exc:
        raise PermissionError(f"Нет прав на запись: {path}") from exc
    except OSError as exc:
        raise OSError(f"Ошибка записи {path}: {exc}") from exc


def parse_args(argv: list[str] | None = None):
    parser = argparse.ArgumentParser(description="CLI для обработки текстовых данных (Closure_1).")
    parser.add_argument("-i", "--input", required=True, help="Путь к входному .txt файлу")
    parser.add_argument("-o", "--output", default="data/output.txt", help="Путь к выходному файлу")
    parser.add_argument("-m", "--mode", choices=["process", "analyze", "stats"], default="process", help="Режим работы")
    parser.add_argument("-v", "--verbose", action="store_true", help="Подробный вывод (DEBUG)")
    parser.add_argument("--old", type=str, default=None, help="Заменяемая подстрока")
    parser.add_argument("--new", type=str, default="", help="Новая подстрока")
    parser.add_argument("--prefix", type=str, default=None, help="Префикс для каждой строки")
    parser.add_argument("--min-length", type=int, default=None, help="Минимальная длина слова")
    return parser.parse_args(argv)


def build_filters(args: argparse.Namespace):
    filters = []
    if args.old is not None:
        filters.append(create_replacer(args.old, args.new))
    if args.prefix is not None:
        filters.append(create_prefix_adder(args.prefix))
    if args.min_length is not None:
        filters.append(create_word_filter(args.min_length))
    return filters

def mode_process(data: str, args: argparse.Namespace, logger: logging.Logger):
    filters = build_filters(args)
    if not filters:
        logger.warning("Фильтры не заданы — возвращаю исходные данные")
        return data
    processor = TextProcessor(filters)
    result = processor.process(data)
    logger.info("Режим process: фильтров=%d, символов=%d", len(filters), len(result))
    return result

def mode_analyze(data: str, args: argparse.Namespace, logger: logging.Logger):
    analyzer = TextAnalyzer(data)
    filters = build_filters(args)
    if not filters:
        logger.warning("Фильтры не заданы — анализатор не изменял данные")
    for func in filters:
        analyzer(func)
        logger.info("TextAnalyzer применил %s, символов=%d", func.__name__, len(analyzer))
    print(f"Размер данных: {len(analyzer)}")
    print(f"История операций: {analyzer.history()}")
    print(str(analyzer))
    logger.info("Режим analyze: размер=%d, история=%s", len(analyzer), analyzer.history())
    return analyzer.data

def mode_stats(data: str, args: argparse.Namespace, logger: logging.Logger):
    lines = data.splitlines()
    words = data.split()
    unique_chars = len(set(data))
    no_spaces = len("".join(data.split()))
    stats = "\n".join([
        f"Символов всего: {len(data)}",
        f"Символов без пробелов: {no_spaces}",
        f"Слов: {len(words)}",
        f"Строк: {len(lines)}",
        f"Уникальных символов: {unique_chars}",
    ])
    print(stats)
    logger.info("Режим stats: %s", stats.replace("\n", "; "))
    return stats

def main(argv: list[str] | None = None):
    args = parse_args(argv)
    logger = setup_logging(LOG_PATH, verbose=args.verbose)
    logger.info("Запуск textproc-cli версии %s", __version__)
    logger.info("Аргументы: %s", vars(args))

    input_path = Path(args.input)
    try:
        data = load_data(input_path)
    except FileNotFoundError as exc:
        logger.error("%s", exc)
        return 1
    except IsADirectoryError as exc:
        logger.error("%s", exc)
        return 1
    except PermissionError:
        logger.error("Нет прав на чтение: %s", input_path)
        return 1
    except UnicodeDecodeError:
        logger.error("Файл не является корректным UTF-8 текстом: %s", input_path)
        return 3
    except OSError as exc:
        logger.error("Ошибка чтения %s: %s", input_path, exc)
        return 1

    if data == "":
        logger.warning("Входной файл пуст: %s", input_path)

    logger.info("Загружен файл: %s (%d символов)", input_path, len(data))

    if args.mode == "process":
        result = mode_process(data, args, logger)
    elif args.mode == "analyze":
        result = mode_analyze(data, args, logger)
    else:
        result = mode_stats(data, args, logger)

    output_path = Path(args.output)
    try:
        save_data(output_path, result)
    except PermissionError as exc:
        logger.error("%s", exc)
        return 2
    except OSError as exc:
        logger.error("%s", exc)
        return 2

    logger.info("Сохранён файл: %s", output_path)
    if args.verbose:
        logger.debug("Результат сохранён: %s", output_path)
    logger.info("Завершение работы")
    return 0

if __name__ == "__main__":
    sys.exit(main())
