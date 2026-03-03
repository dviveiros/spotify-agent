"""List all playlists for the authenticated Spotify user."""

from auth import get_client

client = get_client()
user_id = client.current_user()["id"]

results = client.current_user_playlists()
playlists = results["items"]
while results["next"]:
    results = client.next(results)
    playlists.extend(results["items"])

print(f"{len(playlists)} playlists:\n")
for pl in playlists:
    owner = pl["owner"]["id"]
    marker = "" if owner == user_id else f"  [by {owner}]"
    print(f"  {pl['name']} ({pl['tracks']['total']} tracks){marker}")
