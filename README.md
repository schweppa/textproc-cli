# textproc-cli

CLI-утилита для обработки текстовых данных.  
Вариант ЛР №8: **Closure_1**. Предметная область — текстовые данные.  
Тип данных на входе — `str`. Формат файла — `.txt`, потому что данные представляют собой плоский текст.

GitHub: https://github.com/schweppa/textproc-cli

## Автор

Бабаева Фарида, студент группы ИТ-7.

## Установка/требовния к Python

Вся утилита основана на базовой библиотеке Python. Дополнительные библиотеки не требуются.

## Формат входного файла 

Пример:
```bash
Привет мир!
Это тестовый текст для анализа.
```

## Структура

- `src/textproc/factories` — `create_replacer`, `create_prefix_adder`, `create_word_filter`, `create_pipeline`;
- `src/textproc/decorators` — `log_calls`, `count_calls`, `retry`;
- `src/textproc/analyzers` — `TextAnalyzer`;
- `src/textproc/pipeline` — `TextProcessor`;
- `main.py` — CLI на `argparse`;
- `tests/` — unit-тесты.

## Запуск

```bash
python main.py --help
python main.py -i data/input.txt -o data/output.txt --mode process --old "мир" --new "Вселенная" --prefix "» " --min-length 4 -v
python main.py -i data/input.txt --mode analyze --old "тест" --new "ТЕСТ" --prefix "» "
python main.py -i data/input.txt --mode stats
```

## Логирование

Логирование настроено через модуль `logging` (`src/textproc/logger.py`, функция `setup_logging()`).
Логи пишутся одновременно в консоль и в файл `data/app.log` (режим `"a"`, UTF-8).

Уровни:
- `DEBUG` — шаги конвейера и вызовы декорированных функций (в консоль — только с `-v`);
- `INFO` — загрузка файла, работа режимов, сохранение результата;
- `WARNING` — пустой файл, не заданы фильтры;
- `ERROR` — ошибки чтения/записи/формата.

Формат строки: `[YYYY-MM-DD HH:MM:SS] [LEVEL] сообщение`.

## Отладка

Отладка выполняется через точки останова (breakpoints) в IDE:
- VS Code: клик слева от строки → `F5`;
- PyCharm: `Shift+F9`;
- также доступен `pdb`.

Исправленный скрипт: `debug/buggy_textproc_fixed.py`.
Отчёт об отладке 7 багов: `debug/debug_report.md`.

## Профилирование

Запуск `cProfile` и `timeit`:
```bash
python debug/profile_run.py