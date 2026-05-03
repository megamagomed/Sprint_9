# Sprint_9

## Автотесты UI для сервиса «Продуктовый помощник»

Проект включает Page Object, фикстуры для подготовки данных, Allure-отчет и Docker/Selenoid-конфигурацию для CI.

## Запуск

Локальный запуск тестов:

```bash
pytest
```

Запуск с сохранением данных для Allure:

```bash
pytest --alluredir=allure-results
```

Генерация Allure-отчета:

```bash
allure generate allure-results -o allure-report
```

Запуск тестов в Docker с Selenoid:

```bash
docker compose up --build --exit-code-from test_docker
```
