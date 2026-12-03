import sys
import argparse
import json

from pathlib import Path
from datetime import datetime
from functools import wraps

from src.musiclibrarycli.factories.filters import (
    create_genre_filter,
    create_duration_filter,
    create_bpm_filter
)
from src.musiclibrarycli.pipeline.musicpipeline import MusicPipeline
from src.musiclibrarycli.analyzers.playlist import Playlist
from src.musiclibrarycli.decorators import log_calls, count_calls

def parse_args():
    parser = argparse.ArgumentParser(description="Обработка и анализ музыкальной библиотеки")
    parser.add_argument(
        "-i", "--input",
        type=Path,
        required=True,
        help="Путь к входному файлу"
    )

    parser.add_argument(
        "-o", "--output",
        type=Path,
        default="data/output.json",
        help="Путь к выходному файлу"
    )

    parser.add_argument(
        "-m", "--mode",
        type=str,
        choices=["process", "analyze", "stats"],
        default="process",
        help="Режим работы программы"
    )

    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Включить подробный вывод"
    )

    parser.add_argument(
        "--genre",
        type=str,
        default=None,
        help="Фильтрация треков по жанру"
    )

    parser.add_argument(
        "--max-seconds",
        type=int,
        default=None,
        help="Максимальная длительность трека в секундах"
    )

    parser.add_argument(
        "--min-bpm",
        type=int,
        default=None,
        help="Минимальное значение BPM"
    )

    parser.add_argument(
        "--max-bpm",
        type=int,
        default=None,
        help="Максимальное значение BPM"
    )
    return parser.parse_args()

def mode_process(data, args):
    """Собирает конвейер из переданных фильтров и применяет его к музыкальной библиотеке"""
    filters = []
    if args.genre is not None:
        filters.append(create_genre_filter(args.genre))
    if args.max_seconds is not None:
        filters.append(create_duration_filter(args.max_seconds))
    if args.min_bpm is not None or args.max_bpm is not None:
        if args.min_bpm is None or args.max_bpm is None:
            raise ValueError("Для фильтра BPM необходимо указать и --min-bpm, и --max-bpm")
        if args.min_bpm > args.max_bpm:
            raise ValueError("Минимальный BPM не может быть больше максимального")
        filters.append(create_bpm_filter(args.min_bpm, args.max_bpm))

    if not filters:
        print("Фильтры не заданы — возвращаю исходные данные")
        return data

    counted_filters = []

    for index, current_filter in enumerate(filters):
        current_filter = logged_filter(current_filter)
        counted_filter = count_calls(current_filter)
        counted_filters.append(counted_filter)
        if args.verbose:
            filters[index] = log_calls(counted_filter)
        else:
            filters[index] = counted_filter

    processor = MusicPipeline(filters)
    result = processor.process(data)

    if args.verbose:
        print("\nКоличество вызовов фильтров:")
        for current_filter in counted_filters:
            print(f"{current_filter.__name__}: {current_filter.call_count}")
    return result

def mode_analyze(data, args):
    """Применяет фильтры через класс Playlist, выводит историю операций и размер плейлиста"""
    playlist = Playlist(data)
    filters = []
    if args.genre is not None:
        filters.append(create_genre_filter(args.genre))
    if args.max_seconds is not None:
        filters.append(create_duration_filter(args.max_seconds))
    if args.min_bpm is not None or args.max_bpm is not None:
        if args.min_bpm is None or args.max_bpm is None:
            raise ValueError("Для фильтра BPM необходимо указать оба значения")
        if args.min_bpm > args.max_bpm:
            raise ValueError("Минимальный BPM не может быть больше максимального")
        filters.append(create_bpm_filter(args.min_bpm, args.max_bpm))

    if not filters:
        print("Фильтры не заданы — анализируем исходный плейлист")

    counted_filters = []

    for current_filter in filters:
        current_filter = logged_filter(current_filter)
        counted_filter = count_calls(current_filter)
        counted_filters.append(counted_filter)

        if args.verbose:
            current_filter = log_calls(counted_filter)
        else:
            current_filter = counted_filter
        playlist(current_filter)

        if args.verbose:
            print(f"\nПрименён фильтр: {current_filter.__name__}")
            print(playlist)
            print(f"Количество вызовов: {counted_filter.call_count}")

    if playlist.history():
        print("\nИстория операций:")
        for operation in playlist.history():
            print(f"- {operation}")
    else:
        print("\nИстория операций пуста")
    print("\nИтоговый размер плейлиста:", len(playlist))
    return playlist

def mode_stats(data, args):
    """Режим отображения статистики библиотеки"""
    playlist = Playlist(data)
    print("\nСТАТИСТИКА МУЗЫКАЛЬНОЙ БИБЛИОТЕКИ")
    print("-" * 40)
    print(playlist)
    if playlist.history():
        print("\nИстория операций:")
        for operation in playlist.history():
            print(f"- {operation}")
    else:
        print("\nИстория операций пуста")
    return data

def write_log(level, message):
    log_path = Path(__file__).resolve().parent / "data" / "app.log"
    try:
        log_path.parent.mkdir(parents=True, exist_ok=True)

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with log_path.open("a", encoding="utf-8") as file:
            file.write(f"[{timestamp}] [{level}] {message}\n")
    except OSError as error:
        print(f"Не удалось записать журнал: {error}", file=sys.stderr)

def logged_filter(filter_func):
    """Обёртка для записи результата фильтрации в журнал"""
    @wraps(filter_func)
    def wrapper(tracks):
        result = filter_func(tracks)
        write_log(
            "INFO",
            f"Применён фильтр: {filter_func.__name__}. "
            f"Осталось треков: {len(result)}"
        )
        return result
    return wrapper

def load_data(input_path):
    input_path = Path(input_path)
    try:
        if not input_path.exists():
            raise FileNotFoundError
        if not input_path.is_file():
            raise IsADirectoryError
        content = input_path.read_text(encoding="utf-8")
        if not content.strip():
            write_log("WARNING", f"Файл {input_path} пуст")
            print("Предупреждение: входной файл пуст")
            write_log("INFO",f"Данные загружены из {input_path}. Количество треков: 0")
            return [], 0

        data = json.loads(content)

        if not isinstance(data, list):
            raise ValueError("В корне JSON должен находиться список треков")

        required_fields = {"title", "artist", "genre", "duration", "bpm"}

        for index, track in enumerate(data):
            if not isinstance(track, dict):
                raise ValueError(f"Трек № {index + 1} должен быть объектом")
            missing_fields = required_fields - track.keys()
            if missing_fields:
                raise ValueError(f"В треке № {index + 1} отсутствуют поля: {', '.join(sorted(missing_fields))}")

        write_log("INFO", f"Данные загружены из {input_path}. Количество треков: {len(data)}")
        return data, 0

    except FileNotFoundError:
        message = f"Файл не найден: {input_path}"
        print(message, file=sys.stderr)
        write_log("ERROR", message)
        return None, 1

    except IsADirectoryError:
        message = f"Указанный путь является папкой, а не файлом: {input_path}"
        print(message, file=sys.stderr)
        write_log("ERROR", message)
        return None, 1

    except PermissionError:
        message = f"Нет прав на чтение файла: {input_path}"
        print(message, file=sys.stderr)
        write_log("ERROR", message)
        return None, 1

    except (json.JSONDecodeError, ValueError, UnicodeDecodeError) as error:
        message = f"Некорректный формат файла {input_path}: {error}"
        print(message, file=sys.stderr)
        write_log("ERROR", message)
        return None, 3

    except OSError as error:
        message = f"Ошибка чтения файла {input_path}: {error}"
        print(message, file=sys.stderr)
        write_log("ERROR", message)
        return None, 1

def save_data(output_path, data):
    output_path = Path(output_path)

    try:
        output_path.parent.mkdir(parents=True, exist_ok=True)

        content = json.dumps(
            data,
            ensure_ascii=False,
            indent=4
        )

        output_path.write_text(content, encoding="utf-8")

        message = f"Результат сохранён: {output_path}"
        print(message)
        write_log("INFO", message)

        return 0

    except PermissionError:
        message = f"Нет прав на запись файла: {output_path}"
        print(message, file=sys.stderr)
        write_log("ERROR", message)
        return 2

def main() -> int:
    write_log("INFO", "Запуск программы. Версия 1.0")
    args = parse_args()
    write_log("INFO", f"Аргументы программы: {vars(args)}")
    data, exit_code = load_data(args.input)

    if exit_code != 0:
        write_log("INFO", f"Завершение программы с кодом {exit_code}")
        return exit_code
    if args.verbose:
        print(f"Загружено записей: {len(data)}")
        print(f"Входной файл: {args.input}")
        print(f"Выходной файл: {args.output}")
        print(f"Выбранный режим: {args.mode}")
    modes = {
        "process": mode_process,
        "analyze": mode_analyze,
        "stats": mode_stats
    }
    write_log("INFO", f"Выбран режим: {args.mode}")
    try:
        counted_mode = count_calls(modes[args.mode])
        if args.verbose:
            selected_mode = log_calls(counted_mode)
        else:
            selected_mode = counted_mode
        result = selected_mode(data, args)

        if args.verbose:
            print(f"\nКоличество вызовов режима: {counted_mode.call_count}")

        exit_code = 0
        if args.mode == "process":
            exit_code = save_data(args.output, result)
        write_log("INFO", f"Завершение программы с кодом {exit_code}")
        return exit_code

    except (ValueError, KeyError, TypeError) as error:
        message = f"Ошибка обработки данных: {error}"
        print(message, file=sys.stderr)
        write_log("ERROR", message)
        write_log("INFO", "Завершение программы с кодом 3")
        return 3


if __name__ == "__main__":
    sys.exit(main())