# Todo API

FastAPI + PostgreSQL + PostgreSQL 14.0 + Docker.

## Архитектура

- app/api/routers — HTTP-слой
- app/services — бизнес-логика
- app/repositories — доступ к БД
- app/models — ORM-модели
- app/schemas — Pydantic-схемы
- app/db — engine, session, get_db
- app/core — конфигурация

## Запуск локально

    pip install -r requirements.txt
    uvicorn main:app --port 8080 --reload

## Запуск через Docker

    docker compose up --build

Swagger: http://127.0.0.1:8080/docs

## Эндпоинты

- GET /tasks
- POST /tasks — { "title": "..." }
- PATCH /tasks/{task_id}
- DELETE /tasks/{task_id}
