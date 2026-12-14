# Python concurrency exercises: exam simulation and async downloads

[Русская версия](README.ru.md)

Two Python exercises: a multiprocessing exam simulation and an asynchronous image downloader.

## Overview

- `exercise0`: exam simulation with students, examiners, queues and a lunch break.
- `exercise1`: asynchronous image downloader using `asyncio`, `aiohttp` and `aiofiles`, with a status table.

## Results

- Multiprocessing exam model with shared state.
- Async download of multiple images with error handling and a status table.
- Input data for students, examiners and questions.

## Repository layout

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

## How to run

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python src/exercise0/task0.py
python src/exercise1/task1.py
```

## Limitations

- Lab exercises, not production code.
- Exercise1 needs network access for image downloads.
- The original assignment materials are not included.

## License

MIT for the original Python code. See [LICENSE](LICENSE) and [NOTICE](NOTICE).
