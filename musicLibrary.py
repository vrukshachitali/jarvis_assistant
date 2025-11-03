"""
Simple musicLibrary module used by main.py.
Provides a `music` dict mapping normalized song names to URLs and a helper to list or lookup songs.
"""

music = {
    "never gonna give you up": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
    "shape of you": "https://www.youtube.com/watch?v=JGwWNGJdvx8",
    "bohemian rhapsody": "https://www.youtube.com/watch?v=fJ9rUzIMcZQ",
    "saiyaara": "https://www.youtube.com/watch?v=BSJa1UytM8w&list=RDBSJa1UytM8w&start_radio=1&pp=ygUOc2FpeWFhcmEgc29uZyCgBwE%3D",
}


def list_songs():
    """Return a sorted list of available song titles."""
    return sorted(music.keys())


def find_song(query: str):
    """Try to find a song by exact or partial match (case-insensitive). Returns (title, url) or (None, None)."""
    q = query.strip().lower()
    # Exact match
    if q in music:
        return q, music[q]
    # Partial match
    for title in music:
        if q in title:
            return title, music[title]
    return None, None
