"""Чтение и подготовка данных."""
import pandas as pd


class DataError(Exception):
    """Понятная пользователю ошибка в данных."""


def read_table(path):
    """Читает CSV-файл в DataFrame."""
    try:
        return pd.read_csv(path)
    except FileNotFoundError as error:
        raise DataError(f"Файл не найден: {path}") from error
    except (OSError, ValueError) as error:
        message = f"Не удалось прочитать файл {path}: {error}"
        raise DataError(message) from error


def drop_gaps(table):
    """Убирает строки с пропусками и нумерует строки заново."""
    return table.dropna().reset_index(drop=True)
