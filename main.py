"""Запуск: python main.py [файл.csv] [столбец]."""
import argparse
import sys

from analyzer.loader import DataError, drop_gaps, read_table
from analyzer.output import build_report, save_histogram
from analyzer.stats import summarize


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description="Мини-анализатор CSV-данных")
    parser.add_argument("path", nargs="?", default="data/weather.csv")
    parser.add_argument("column", nargs="?", default="temperature")
    return parser.parse_args(argv)


def main(argv=None):
    """Возвращает 0 при успехе и 1 при ошибке в данных."""
    args = parse_args(argv)
    try:
        table = drop_gaps(read_table(args.path))
        summary = summarize(table, args.column)
    except DataError as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        return 1
    print(build_report(summary, args.column))
    print(f"График: {save_histogram(table, args.column)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
