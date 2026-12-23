"""Вычисление показателей по столбцу."""
from pandas.api.types import is_numeric_dtype

from analyzer.loader import DataError


def summarize(table, column):
    """Возвращает количество, среднее, минимум и максимум столбца."""
    if column not in table.columns:
        raise DataError(f"Нет столбца: {column}")
    series = table[column]
    if series.empty or not is_numeric_dtype(series):
        raise DataError(f"В столбце {column} нет числовых данных")
    return {
        "count": int(series.count()),
        "mean": float(series.mean()),
        "min": float(series.min()),
        "max": float(series.max()),
    }
