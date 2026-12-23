# Архитектура

Программа работает как конвейер:

    CSV -> loader -> stats -> output -> отчёт и график

| Модуль | Функции |
|---|---|
| analyzer/loader.py | `read_table(path)`, `drop_gaps(table)` |
| analyzer/stats.py | `summarize(table, column)` возвращает словарь |
| analyzer/output.py | `build_report(summary, column)`, `save_histogram(table, column, target)` |

Каждый модуль отвечает за одну задачу. Между собой они обмениваются таблицей и словарём. Ошибки данных передаются исключением `DataError`, которое обрабатывает `main.py`.
