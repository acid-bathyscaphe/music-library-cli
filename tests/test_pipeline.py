import unittest
from src.musiclibrarycli.pipeline import MusicPipeline
from src.musiclibrarycli.factories import create_genre_filter, create_duration_filter

class TestMusicPipeline(unittest.TestCase):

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
        self.filters = [create_genre_filter("Rock"), create_duration_filter(200)]
        self.pipeline = MusicPipeline(self.filters)

    def test_process(self):
        result = self.pipeline.process(self.tracks)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["genre"], "Rock")

    def test_pipeline_length(self):
        self.assertEqual(len(self.pipeline), 2)

    def test_pipeline_iteration(self):
        result = list(self.pipeline)
        self.assertEqual(len(result), 2)
