class Playlist:
    """Класс для хранения и фильтрации треков"""
    def __init__(self, tracks):
        """Создаёт плейлист
        Args:
            tracks (list): Начальный список треков
        """
        self._tracks = list(tracks)
        self._history = []

    def __call__(self, filter_func):
        """Применяет фильтр к трекам и сохраняет его имя в истории
        Args:
            filter_func (function): Функция-фильтр
        Returns:
            Playlist: Текущий объект плейлиста
        """
        self._tracks = filter_func(self._tracks)
        filter_name = getattr(filter_func, "__name__", filter_func.__class__.__name__)
        self._history.append(filter_name)
        return self

    def __len__(self):
        """Возвращает количество треков в плейлисте"""
        return len(self._tracks)

    def __str__(self):
        """Возвращает красивое представление первых трёх треков"""
        if not self._tracks:
            return "Плейлист пуст"
        first_tracks = self._tracks[:3]
        track_descriptions = [f"{track['title']} — {track['artist']}" for track in first_tracks]
        result = "\n".join(track_descriptions)
        if len(self._tracks) > 3:
            result += f"\n... и ещё {len(self._tracks) - 3} треков"
        return f"Плейлист: {len(self._tracks)} треков\n{result}"

    def history(self):
        """Возвращает список имён применённых фильтров"""
        return self._history.copy()