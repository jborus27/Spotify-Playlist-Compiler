#setup
import spotipy as s
from spotipy.oauth2 import SpotifyOAuth

SPOTIPY_CLIENT_ID = ##clientid
SPOTIPY_CLIENT_SECRET = ##clientsecret
SPOTIPY_REDIRECT_URI = ##uri

scope = "playlist-read-private playlist-modify-private playlist-read-collaborative playlist-modify-public"

sp = s.Spotify(auth_manager=SpotifyOAuth(client_id=SPOTIPY_CLIENT_ID,
                                               client_secret=SPOTIPY_CLIENT_SECRET,
                                               redirect_uri=SPOTIPY_REDIRECT_URI,
                                               scope = scope))
print("successfully connected")

#lists
playlistsInit = []
playlists = []
songsInit = []
songs = []


#code

##set response to the current number of playlists
response = sp.current_user_playlists(limit=50, offset=0)

while response:
    ##add all of these playlists to playlistsInit
    playlistsInit.extend(response['items'])

    if response['next']:
        response = sp.next(response)
    else:
        break
for playlist in playlistsInit:
    playlists.append(playlist['id'])
    
for playlist in playlists:
    response = sp.playlist_items(playlist, limit=100, offset=0)

    while response:
        songs.extend([item['track']['id'] for item in response['items'] if item.get('track')])
        response = sp.next(response) if response.get('next') else None

print('retrieved songs')
for song in songsInit:
    songs.append(song['id'])
print('created song list')

target_playlist_id = ##targetid
existing_songs = set()

response = sp.playlist_items(target_playlist_id, limit=100, offset=0)
while response:
    existing_songs.update([item['track']['id'] for item in response.get('items', []) if item.get('track')])
    response = sp.next(response) if response.get('next') else None
    
new_songs = [song for song in songs if song not in existing_songs]

valid_songs = []
for song in new_songs:
    # Check if song is a valid track URI (can also check for valid URL if needed)
    if isinstance(song, str) and len(song) > 0:
        valid_songs.append(song)

# Add valid songs to the target playlist
if valid_songs:
    for i in range(0, len(valid_songs), 100):
        sp.playlist_add_items(target_playlist_id, valid_songs[i:i+100])
else:
    print('No valid new songs to add.')
