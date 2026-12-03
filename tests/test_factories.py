import unittest
from src.musiclibrarycli.factories import (
    create_genre_filter,
    create_duration_filter,
    create_bpm_filter
)

class TestFactories(unittest.TestCase):
    def setUp(self):
        self.tracks = [
            {
                "title": "Track 1",
                "artist": "Artist 1",
                "genre": "Rock",
                "duration": 180,
                "bpm": 120
            },
            {
                "title": "Track 2",
                "artist": "Artist 2",
                "genre": "Pop",
                "duration": 240,
                "bpm": 140
            }
        ]

    def test_genre_filter(self):
        filter_func = create_genre_filter("Rock")
        result = filter_func(self.tracks)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["genre"], "Rock")

    def test_duration_filter(self):
        filter_func = create_duration_filter(200)
        result = filter_func(self.tracks)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["duration"], 180)

    def test_bpm_filter(self):
        filter_func = create_bpm_filter(110, 130)
        result = filter_func(self.tracks)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["bpm"], 120)