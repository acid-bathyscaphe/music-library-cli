import unittest
from src.musiclibrarycli.analyzers import Playlist
from src.musiclibrarycli.factories import create_genre_filter

class TestPlaylist(unittest.TestCase):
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
        self.playlist = Playlist(self.tracks)

    def test_playlist_length(self):
        self.assertEqual(len(self.playlist), 2)

    def test_playlist_filter(self):
        filter_func = create_genre_filter("Rock")
        self.playlist(filter_func)
        self.assertEqual(len(self.playlist), 1)

    def test_playlist_history(self):
        filter_func = create_genre_filter("Rock")
        self.playlist(filter_func)
        self.assertEqual(len(self.playlist.history()), 1)