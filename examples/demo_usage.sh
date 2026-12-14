#!/usr/bin/env bash
set -e
python main.py -i data/input.txt -o data/output.txt --mode process --old "мир" --new "Вселенная" --prefix ">> " --min_length 4 -v
python main.py -i data/input.txt --mode analyze --pld "тест" -- new "ТЕСТ" --prefix ">> "
python main.py -i data/input.txt --mode stats