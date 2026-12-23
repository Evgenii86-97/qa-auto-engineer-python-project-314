# Тестирование канбан-доски с Selenium (Python)

[![Hexlet Check](https://github.com/Evgenii86-97/qa-auto-engineer-python-project-314/actions/workflows/hexlet-check.yml/badge.svg)](https://github.com/Evgenii86-97/qa-auto-engineer-python-project-314/actions/workflows/hexlet-check.yml)
[![Quality Gate Status](https://sonarcloud.io/api/project_badges/measure?project=Evgenii86-97_qa-auto-engineer-python-project-314&metric=alert_status)](https://sonarcloud.io/summary/new_code?id=Evgenii86-97_qa-auto-engineer-python-project-314)

Автоматизированные UI-тесты приложения Kanban Task Manager с использованием Selenium WebDriver и pytest.

Учебный проект Хекслета: https://ru.hexlet.io/programs/qa-auto-engineer-python

Демонстрация работы приложения: https://files.hexlet.app/a/p16xy7

## Стек

- Python
- Selenium WebDriver
- pytest
- uv
- Docker

## Требования

- Git
- Python 3.15 или новее
- uv
- Docker Desktop или Docker Engine

## Установка

Клонируйте репозиторий:

```bash
git clone https://github.com/Evgenii86-97/qa-auto-engineer-python-project-314.git
cd qa-auto-engineer-python-project-314
```

Установите зависимости:

```bash
make install
```

## Запуск приложения

Запустите Docker-контейнер с приложением:

```bash
make start
```

После запуска приложение будет доступно по адресу:

http://localhost:5173

Оставьте этот терминал работающим.

## Запуск тестов

Откройте второй терминал, перейдите в каталог проекта и выполните:

```bash
cd /mnt/c/Projects/qa-auto-engineer-python-project-314
APP_BASE_URL=http://localhost:5173 make test
```

Для запуска тестов приложение должно быть предварительно запущено.

## Остановка приложения

Выполните команду в отдельном терминале:

```bash
make stop
```

## Структура проекта

- `pages/` — Page Object классы для работы со страницами приложения.
- `tests/` — UI-тесты.
- `conftest.py` — фикстуры pytest.
- `pyproject.toml` — настройки проекта и зависимости.
- `uv.lock` — зафиксированные версии зависимостей.
- `Makefile` — команды установки, запуска, остановки приложения и тестирования.
- `.github/workflows/` — автоматизированные проверки GitHub Actions.
