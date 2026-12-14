# Упражнения Python: симуляция экзамена и асинхронные загрузки

[English version](README.md)

Два упражнения Python: симуляция экзамена на multiprocessing и асинхронная загрузка изображений.

## Обзор

- `exercise0`: симуляция экзамена со студентами, экзаменаторами, очередями и обедом.
- `exercise1`: асинхронная загрузка изображений на `asyncio`, `aiohttp` и `aiofiles` с таблицей статусов.

## Результаты

- Модель экзамена на multiprocessing с общим состоянием.
- Асинхронная загрузка нескольких изображений с обработкой ошибок и таблицей статусов.
- Входные данные студентов, экзаменаторов и вопросов.

## Структура репозитория

```text
.
├── .gitignore
├── LICENSE
├── NOTICE
├── requirements.txt
└── src
    ├── exercise0
    └── exercise1
```

## Как запустить

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python src/exercise0/task0.py
python src/exercise1/task1.py
```

## Ограничения

- Учебные упражнения, не продакшен-код.
- Для exercise1 нужен доступ в сеть.
- Материалы задания не включены.

## Лицензия

MIT для оригинального Python-кода. См. [LICENSE](LICENSE) и [NOTICE](NOTICE).
