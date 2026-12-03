# musiclibrary-cli

CLI-утилита для работы с плейлистами в формате JSON.

## Вариант и предметная область

Лабораторная работа №8, вариант **Closure_5**. Предметная область — музыкальные треки и плейлисты.

## Формат входных данных

Используется JSON, потому что каждый трек является записью с несколькими полями: названием, исполнителем, жанром, длительностью и BPM.

## Структура проекта

```text
musiclibrary-cli/
├── README.md
├── LICENSE
├── requirements.txt
├── .gitignore
├── main.py
├── data/
│   └── input.json
├── src/
│   └── musiclibrary/
│       ├── __init__.py
│       ├── factories/
│       │   ├── __init__.py
│       │   └── filters.py
│       ├── decorators/
│       │   ├── __init__.py
│       │   └── tools.py
│       ├── analyzers/
│       │   ├── __init__.py
│       │   └── playlist.py
│       └── pipeline/
│           ├── __init__.py
│           └── musicpipeline.py
├── tests/
│   ├── __init__.py 
│   ├── test_factories.py 
│   ├── test_decorators.py 
│   ├── test_analyzers.py 
│   └── test_pipeline.py 
└── examples/ 
    └── demo_usage.sh  
```

## Установка и требования

Требуется Python 3.10 или новее. Внешние библиотеки не используются.


## Примеры запуска

```bash
python main.py --help
python main.py -i data/input.json -o data/output.json --mode process --genre Rock
python main.py -i data/input.json --mode process --max-seconds 220
python main.py -i data/input.json --mode process --min-bpm 100 --max-bpm 140 --verbose
python main.py -i data/input.json --mode analyze --genre Rock
python main.py -i data/input.json --mode stats
```

## Формат входного файла

Входной файл — JSON-массив объектов:

```json
[
  {
    "title": "Heavy Rain",
    "artist": "Artist Two",
    "genre": "Rock",
    "duration": 198,
    "bpm": 132
  }
]
```

Обязательные поля: `title`, `artist`, `genre`, `duration` (секунды), `bpm`.

## Аргументы CLI

| Аргумент                      | Тип | Назначение                                     |
|-------------------------------|---|------------------------------------------------|
| `-i`, `--input`               | str, обязательный | Входной JSON                                   |
| `-o`, `--output`              | str | Выходной JSON, по умолчанию `data/output.json` |
| `-m`, `--mode`                | выбор | `process`, `analyze`, `stats`                  |
| `-v`, `--verbose`             | флаг | Подробный вывод шагов                          |
| `--genre`                     | str | Фильтр по жанру                                |
| `--max-seconds`               | int | Максимальная длительность в секундах           |
| `--min-bpm MIN --max-bpm MAX` | два float | Диапазон BPM                                   |

## Режимы работы

- `process` — применяет переданные фильтры через `MusicPipeline` и сохраняет результат.
- `analyze` — применяет фильтры через `Playlist`, показывает размер и историю операций.
- `stats` — показывает количество треков, выводит первые 3, показывает историю операций

Если фильтры не заданы в режимах `process` и `analyze`, данные остаются без изменений.

## Запуск тестов

```bash
python -m unittest discover -s tests -v
```

## Логирование и коды выхода

Журнал дописывается в `data/app.log`. Коды выхода: `0` — успех; `1` — ошибка чтения/отсутствие файла; `2` — ошибка записи; `3` — некорректный JSON, структура данных или параметры.

## Автор

Шистеров Андрей ИТ-1

## GitHub

Ссылка на публичный репозиторий: https://github.com/acid-bathyscaphe/music-library-cli.git
