# Работа с Git

Первая отправка:

    git init -b main
    git add .
    git commit -m "Первая версия проекта"
    git remote add origin https://github.com/ВАШ_ЛОГИН/data-analyzer.git
    git push -u origin main

Дальше под каждую задачу создаётся отдельная ветка:

    git checkout -b feature-trend
    git add .
    git commit -m "Добавлена линия тренда"
    git push -u origin feature-trend

Затем открывается pull request. После проверки CI и ревью ветку вливают в `main`.
