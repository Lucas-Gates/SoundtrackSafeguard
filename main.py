import os

from flask import Flask, request, session, url_for, redirect

from spotipy import Spotify
from spotipy.oauth2 import SpotifyOAuth
from spotipy.cache_handler import FlaskSessionCacheHandler

song_id = "https://open.spotify.com/track/1ZozJfi8u9cO2Ob8KwiwNT?si=9763dbdd1b6f4997"

app = Flask(__name__)
app.config["SECRET_KEY"] = os.urandom(64)

client_id = "b9387b2f8b6943bca874255624b5015e"
client_secret = "99017979af3d4d3f94d13392e97586a5"
client_uri = "http://localhost:8888/callback"


scope = 'playlist-modify-public'

cache_handler = FlaskSessionCacheHandler(session)

sp_oauth = SpotifyOAuth(
    client_id=client_id,
    client_secret=client_secret,
    redirect_uri=client_uri,
    scope=scope,
    cache_handler=cache_handler,
    show_dialog=True
)

sp = Spotify(auth_manager=sp_oauth)

@app.route('/')
def home():
    if not sp_oauth.validate_token(cache_handler.get_cached_token()):
        auth_url = sp_oauth.get_authorize_url()
        return redirect(auth_url)
    return redirect(url_for('add_song'))

@app.route('/callback')
def callback():
    token_info = sp_oauth.get_access_token(request.args['code'])
    return redirect(url_for('add_song'))

@app.route('/add_song')
def add_song():
    global song_id
    if not sp_oauth.validate_token(cache_handler.get_cached_token()):
        auth_url = sp_oauth.get_authorize_url()
        return redirect(auth_url)
    
    sp.playlist_add_items("6mpaq2x9nqCFacGX5F4Gxl", [f"spotify:track:{song_id}"])
    return "Song added to playlist"

# @app.route('/get_playlists')
# def get_playlists():
#     if not sp_oauth.validate_token(cache_handler.get_cached_token()):
#         auth_url = sp_oauth.get_authorize_url()
#         return redirect(auth_url)
    
#     playlists = sp.current_user_playlists()
#     return str(playlists)
    

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('home'))

def main():
    global song_id
    if not song_id:
        print("Please provide a song id")
        return
    song_id = song_id.split("/")
    song_id = song_id[-1]
    song_id = song_id.split("?")
    song_id = song_id[0]

    app.run(debug=True, port=8888)

if __name__ == '__main__':
    main()
    