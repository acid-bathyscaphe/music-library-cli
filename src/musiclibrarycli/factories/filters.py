def create_genre_filter(genre):
    """Создаёт фильтр, оставляющий треки указанного жанра
    Args:
        genre (str): Жанр, по которому нужно отфильтровать треки
    Returns:
        function: Функция-фильтр с сохранённым жанром
    """

    def transformer(tracks):
        """Оставляет треки с заданным жанром"""
        return [track for track in tracks if track["genre"].casefold() == genre.casefold()]
    transformer.__name__ = f"genre_filter_{genre.lower()}"
    return transformer


def create_duration_filter(max_seconds):
    """Создаёт фильтр по максимальной продолжительности трека
    Args:
        max_seconds (int): Максимальная продолжительность в секундах
    Returns:
        function: Функция-фильтр с сохранённой продолжительностью
    """

    def transformer(tracks):
        """Оставляет треки, не превышающие заданную длительность"""
        return [track for track in tracks if track["duration"] <= max_seconds]
    transformer.__name__ = f"duration_filter_{max_seconds}"
    return transformer


def create_bpm_filter(min_bpm, max_bpm):
    """Создаёт фильтр по диапазону темпа BPM
    Args:
        min_bpm (int): Минимальный темп
        max_bpm (int): Максимальный темп
    Returns:
        function: Функция-фильтр с сохранённым диапазоном BPM
    """
    if min_bpm > max_bpm:
        raise ValueError("Минимальный BPM не может быть больше максимального")

    def transformer(tracks):
        """Оставляет треки с темпом в заданном диапазоне"""
        return [track for track in tracks if min_bpm <= track["bpm"] <= max_bpm]
    transformer.__name__ = f"bpm_filter_{min_bpm}_{max_bpm}"
    return transformer


def create_pipeline(filters):
    """Создаёт функцию, последовательно применяющую фильтры
    Args:
        filters (list): Список функций-фильтров
    Returns:
        function: Общая функция обработки треков
    """
    saved_filters = list(filters)

    def transformer(tracks):
        """Применяет фильтры слева направо"""
        result = tracks
        for current_filter in saved_filters:
            result = current_filter(result)
        return result
    transformer.__name__ = "track_filter_pipeline"
    return transformer