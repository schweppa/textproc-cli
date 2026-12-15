"""Запуск профилирования cProfile и timeit для отчёта ЛР 11 (Closure_1)."""
import cProfile
import io
import pstats
import sys
import timeit
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
for p in (ROOT, SRC):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))


from textproc.factories import (
    create_replacer,
    create_prefix_adder,
    create_word_filter,
    create_pipeline,
)


OUT_DIR = Path(__file__).resolve().parent
TEXT = "Привет мир! Это тестовый текст для анализа."


def profile_mode(mode: str):
    from main import main as cli_main

    pr = cProfile.Profile()
    argv = ["-i", "data/input.txt", "--mode", mode, "-o", "data/output.txt"]
    pr.enable()
    cli_main(argv)
    pr.disable()

    s = io.StringIO()
    ps = pstats.Stats(pr, stream=s).sort_stats("cumulative")
    ps.print_stats(20)
    return s.getvalue()


def main():
    for mode in ("process", "analyze", "stats"):
        report = profile_mode(mode)
        (OUT_DIR / f"cprofile_{mode}.txt").write_text(report, encoding="utf-8")
        print(f"cProfile {mode}: сохранено в debug/cprofile_{mode}.txt")

    replacer = create_replacer("мир", "Вселенная")
    prefix_adder = create_prefix_adder("» ")
    word_filter = create_word_filter(4)
    pipeline = create_pipeline([replacer, prefix_adder, word_filter])

    n = 10000
    results = {
        "replacer": timeit.timeit(lambda: replacer(TEXT), number=n),
        "prefix_adder": timeit.timeit(lambda: prefix_adder(TEXT), number=n),
        "word_filter": timeit.timeit(lambda: word_filter(TEXT), number=n),
        "pipeline": timeit.timeit(lambda: pipeline(TEXT), number=n),
    }
    lines = [f"{name}: {value:.6f} s ({n} вызовов)" for name, value in results.items()]
    out = "\n".join(lines)
    (OUT_DIR / "timeit_output.txt").write_text(out, encoding="utf-8")
    print(out)


if __name__ == "__main__":
    main()