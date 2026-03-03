"""Spotify authentication and client initialization."""

import os
from dotenv import load_dotenv
import spotipy
from spotipy.oauth2 import SpotifyOAuth

load_dotenv()

SCOPES = [
    "user-library-read",
    "user-library-modify",
    "playlist-read-private",
    "playlist-modify-private",
    "playlist-modify-public",
]


def get_client() -> spotipy.Spotify:
    """Return an authenticated Spotify client."""
    return spotipy.Spotify(
        auth_manager=SpotifyOAuth(
            client_id=os.environ["SPOTIFY_CLIENT_ID"],
            client_secret=os.environ["SPOTIFY_CLIENT_SECRET"],
            redirect_uri=os.environ["SPOTIFY_REDIRECT_URI"],
            scope=" ".join(SCOPES),
            cache_path=".spotify_cache",
        )
    )


if __name__ == "__main__":
    client = get_client()
    user = client.current_user()
    print(f"Authenticated as: {user['display_name']} ({user['id']})")
