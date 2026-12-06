# URL Shortener API

REST API для сокращения ссылок на FastAPI и SQLAlchemy.

## Стек
* Python 3.14
* FastAPI
* SQLAlchemy
* SQLite (для локальной разработки)
* Pydantic

## Функционал
* Создание короткой ссылки (POST /shorten)
* Получение оригинальной ссылки по короткому коду (GET /{short_code})

## Как запустить локально
1. Клонировать репозиторий: `git clone ...`
2. Установить зависимости: `pip install -r requirements.txt`
3. Запустить сервер: `uvicorn main:app --reload`
4. Открыть документацию: `http://127.0.0.1:8000/docs`
