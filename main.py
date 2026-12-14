from __future__ import annotations

import argparse
import logging
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from textproc import TextAnalyzer, TextProcessor, __version__
from textproc.factories import (
    create_replacer,
    create_prefix_adder,
    create_word_filter,
)
LOG_PATH = Path("data/app.log")

def write_log(level:str, message: str):
    try:
        LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
        ts = datetime.now().strftime("%Y-%m-%d %H:%S")
        with LOG_PATH.open("a", encoding="utf-8") as file:
            file.write(f"[{ts}] [{level}] {message}\n")
    except OSError as exc:
        print(f"Не удалось записать лог: {exc}", file=sys.strderr)

def load_data(path: Path):
    if not path.exists():
        raise FileNotFoundError(f"Входной файл не найден: {path}")
    if path.is_dir():
        raise IsADirectoryError(f"путь является папкой, а не файлом")
    with path.open("r", encoding="utf-8") as file:
        return file.read()

def save_data(path: Path, data: str):
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(data, encoding="utf-8")
    except PermissionError as exc:
        raise PermissionError(f"Недостаточно прав на запись: {path}")
    except OSError as exc:
        raise OSError(F"Ошибка записи{path}: {exc}")

def parse_args(argv: list[str] | None = None):
    parser = argparse.ArgumentParser(
        description="CLI для обработки тестовых данные"
    )
    parser.add_argument("-i", "--input", required=True, help="Путь к входному файлу")
    parser.add_argument(
        "-o", "--output", default="data/output.txt", help="Путь к выходному файлу"
        )
    parser.add_argument(
        "-m", "--mode", choices=["process", "analyze", "stats"], default="process", help ="Режим работы: process, analyze, stats"
    )
    parser.add_argument(
        "-v", "--verbose", action="store_true", help="Пробный вывод"
    )
    parser.add_argument(
        "--new", type=str, default="",
        help="Новая подстрока вместо --old"
    )
    parser.add_argument(
        "--old", type=str, default=None, help="Заменяемая подстрока"
    )
    parser.add_argument(
        "--prefix", type=str, default=None, help="Префикс для каждой строки"
    )
    parser.add_argument(
        "--min-length", type=int, default=None, help="Мин. длина слов"
    )
    return parser.parse_args(argv)

def build_filters(args: argparse.Namespace):
    filters = []
    if args.old is not None:
        filters.append(create_replacer(args.old,args.new))
    if args.prefix is not None:
        filters.append(create_prefix_adder(args.prefix))
    if args.min_length is not None:
            filters.append(create_word_filter(args.min_length))
    return filters

def mode_process(data: str, args: argparse.Namespace):
    filters = build_filters(args)
    if not filters:
        msg = "Фильтры не заданы - возвращение исходных данных"
        print(msg)
        write_log("WARNING", msg)
        return data
    processor = TextProcessor(filters)
    result = processor.process(data)
    write_log("INFO", f"Режим process: фильтров={len(filters)}, символов={len(result)}")
    return result

def mode_analyze(data: str, args: argparse.Namespace):
    analyzer = TextAnalyzer(data)
    filters = build_filters(args)
    if not filters:
        msg = "Фильтры не заданы - анализатор не изменял данные"
        print(msg)
        write_log("WARNING", msg)
    for func in filters:
        analyzer(func)
        write_log("INFO", f"TextAnalyzer применил {func.__name__}, символов={len(analyzer)}")
    print(f"Размер данных: {len(analyzer)}")
    print(f"История операций: {analyzer.history()}")
    print(str(analyzer))
    write_log("INFO", f"Режим analyze: размер={len(analyzer)}, история={analyzer.history()}")
    return analyzer.data

def mode_stats(data: str, args: argparse.Namespace):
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
    write_log("INFO", f"Режим stats: {stats.replace(chr(10), '; ')}")
    return stats

def main(argv: list[str] | None = None):
    args = parse_args(argv)

    logging.basicConfig(
        level=logging.INFO if args.verbose else logging.WARNING,
        format="%(levelname)s %(name)s: %(message)s",
        stream=sys.stdout,
        force=True,
    )

    write_log("INFO", f"Запуск textproc-cli версии {__version__}")
    write_log("INFO", f"Аргументы: {vars(args)}")

    input_path = Path(args.input)
    try:
        data = load_data(input_path)
    except FileNotFoundError as exc:
        print(exc, file=sys.stderr)
        write_log("ERROR", str(exc))
        return 1
    except IsADirectoryError as exc:
        print(exc, file=sys.stderr)
        write_log("ERROR", str(exc))
        return 1
    except PermissionError as exc:
        print(f"Недостаточно прав на чтение: {input_path}", file=sys.stderr)
        write_log("ERROR", str(exc))
        return 1
    except UnicodeDecodeError as exc:
        print(f"Файл не является корректный  UTF-8 текстом: {input_path}", file=sys.stderr)
        write_log("ERROR", str(exc))
        return 1
    except OSError as exc:
        print(f"Ошибка чтения: {input_path}: {exc}", file=sys.stderr)
        write_log("ERROR", str(exc))
        return 1

    if data == "":
        msg = f"Входной файл пуст: {input_path}"
        print(msg, file=sys.stderr)
        write_log("WARNING", msg)

    write_log("INFO", f"Загружен файл: {input_path} ({len(data)} символов)")

    if args.mode == "process":
        result = mode_process(data, args)
    elif args.mode == "analyze":
        result = mode_analyze(data, args)
    else:
        result = mode_stats(data, args)

    output_path = Path(args.output)
    try:
        save_data(output_path, result)
    except PermissionError as exc:
        print(exc, file=sys.stderr)
        write_log("ERROR", str(exc))
        return 2
    except OSError as exc:
        print(exc, file=sys.stderr)
        write_log("ERROR", str(exc))
        return 2

    write_log("INFO", f"Файл сохранен: {output_path}")
    if args.verbose:
        print(f"Результат сохранен: {output_path}")

    write_log("INFO", "Завершение работы")
    return 0

if __name__ == "__main__":
    sys.exit(main())
        
