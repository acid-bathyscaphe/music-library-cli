class MusicPipeline:
    """Конвейер последовательной обработки музыкальных треков"""
    def __init__(self, filters):
        """Создаёт конвейер из списка фильтров
        Args:
            filters (list): Список функций-фильтров
        """
        self._filters = list(filters)

    def process(self, tracks):
        """Последовательно применяет фильтры с логированием
        Args:
            tracks (list): Список музыкальных треков
        Returns:
            list: Результат последовательной фильтрации
        """
        result = tracks

        for current_filter in self._filters:
            result = current_filter(result)
            print(f"\n[PIPELINE] Фильтр: {current_filter.__name__}")
            print(f"[PIPELINE] Осталось треков: {len(result)}")
            for track in result:
                print(f"  {track['title']} — {track['artist']}")
        return result

    def __len__(self):
        """Возвращает количество фильтров в конвейере"""
        return len(self._filters)

    def __iter__(self):
        """Возвращает итератор по функциям-фильтрам"""
        return iter(self._filters)