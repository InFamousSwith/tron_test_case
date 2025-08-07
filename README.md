# Tron Wallet Info API

Простой API на FastAPI для получения информации о Tron-кошельках и сохранения запросов в базу данных.

## Структура проекта
```
├── app/
│ ├── main.py                 # FastAPI приложение
│ ├── tron_client.py          # Логика взаимодействия с Tron
│ ├── models.py               # ORM модели SQLAlchemy
│ ├── schemas.py              # Pydantic схемы для валидации запросов и ответов
│ ├── database.py             # Настройка подключения и сессий SQLAlchemy
│ └── tests/
│   ├── test_db.py            # Тесты работы с базой данных
│   ├── test_endpoints.py     # Тесты API эндпоинтов
├── requirements.txt          # Список зависимостей
└── README.md                 # Документация по проекту
```

## Запуск

### Запуск сервера FastAPI

```
python main.py
```

### Использование API

#### POST /wallet

Отправьте JSON с полем "address" (адрес Tron кошелька), чтобы получить информацию о кошельке.

Пример запроса:

{
  "address": "TVs9QwPRe3DfJKv7XvdVRLqH7Xy67TNS4b"
}

#### GET /get_last_requests

Получить список последних запросов к API.


## Тестирование
Запуск тестов осуществляется командой в терминале:

```
pytest -v
```
