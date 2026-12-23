"""Текстовый отчёт и гистограмма."""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt  # noqa: E402

LABELS = (("mean", "среднее"), ("min", "минимум"), ("max", "максимум"))


def build_report(summary, column):
    """Собирает отчёт в виде строки."""
    lines = [f"Результаты по столбцу «{column}»:",
             f"  всего значений: {summary['count']}"]
    lines += [f"  {title}: {summary[key]:.2f}" for key, title in LABELS]
    return "\n".join(lines)


def save_histogram(table, column, target="output/histogram.png"):
    """Сохраняет гистограмму в PNG и возвращает путь к файлу."""
    target = Path(target)
    target.parent.mkdir(parents=True, exist_ok=True)
    figure, axes = plt.subplots()
    axes.hist(table[column], bins=10, edgecolor="black")
    axes.set_title(f"Гистограмма: {column}")
    axes.set_xlabel(column)
    axes.set_ylabel("Количество")
    figure.tight_layout()
    figure.savefig(target)
    plt.close(figure)
    return str(target)
