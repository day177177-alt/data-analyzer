# Анализатор данных

Учебный проект по дисциплине «Процессы разработки ПО» (ОП.09), КТ2.
Выполнил: Абдуллаев Мухторджон.

Программа читает CSV-файл, удаляет строки с пропусками, считает статистику по выбранному столбцу и строит гистограмму.

## Установка и запуск

    pip install -r requirements.txt
    python main.py

По умолчанию берётся `data/weather.csv`, столбец `temperature`. Можно указать свои:

    python main.py data/weather.csv humidity

Отчёт выводится в консоль, график сохраняется в `output/histogram.png`.

## Проверки

    pytest
    flake8 analyzer tests main.py conftest.py

## Структура

    main.py              точка входа
    analyzer/loader.py   загрузка и очистка
    analyzer/stats.py    расчёт показателей
    analyzer/output.py   отчёт и график
    tests/               тесты
    data/weather.csv     пример данных
    docs/                документация проекта

## Документация

- [Бэклог](docs/backlog.md)
- [Требования](docs/requirements.md)
- [Доска](docs/board.md)
- [План спринта](docs/sprint-plan.md)
- [Архитектура](docs/architecture.md)
- [Ретроспектива](docs/retro.md)
- [Работа с Git](docs/git-setup.md)
