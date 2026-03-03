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


def _auth_manager() -> SpotifyOAuth:
    return SpotifyOAuth(
        client_id=os.environ["SPOTIFY_CLIENT_ID"],
        client_secret=os.environ["SPOTIFY_CLIENT_SECRET"],
        redirect_uri=os.environ["SPOTIFY_REDIRECT_URI"],
        scope=" ".join(SCOPES),
        cache_path=".spotify_cache",
        open_browser=False,
    )


def get_client() -> spotipy.Spotify:
    """Return an authenticated Spotify client."""
    return spotipy.Spotify(auth_manager=_auth_manager())


if __name__ == "__main__":
    manager = _auth_manager()

    if not manager.get_cached_token():
        url = manager.get_authorize_url()
        print("\nOpen this URL in your browser and authorize the app:")
        print(f"\n  {url}\n")
        redirected = input("Paste the full redirect URL here: ").strip()
        code = manager.parse_response_code(redirected)
        manager.get_access_token(code, as_dict=False)

    client = spotipy.Spotify(auth_manager=manager)
    user = client.current_user()
    print(f"\nAuthenticated as: {user['display_name']} ({user['id']})")
