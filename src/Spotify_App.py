import os
from flask import Flask, request, session, url_for, redirect
from spotipy import Spotify
from spotipy.oauth2 import SpotifyOAuth
from spotipy.cache_handler import FlaskSessionCacheHandler

class Song:
    def __init__(self, track, artist, playlist_name="Practice Playlist"):
        self.track = track
        self.artist = artist
        if playlist_name == "":
            self.playlist_name = "Practice Playlist"
        else:
            self.playlist_name = playlist_name

    def get_song_id(self, sp):
        results = sp.search(q=f"{self.track} {self.artist}", limit=1, type='track')
        song_id = results['tracks']['items'][0]['id']
        return song_id
    
    def get_first_lyrics(self, sp):
        lyrics = sp.audio_analysis(self.get_song_id(sp))
        return lyrics['sections'][0]['text']

    def get_track(self):
        return self.track
    
    def get_artist(self):
        return self.artist

    def __str__(self):
        return f"{self.track} by {self.artist}"
        
class SpotifyApp:
    def __init__(self, song: Song):
        self.app = Flask(__name__)
        self.app.config["SECRET_KEY"] = os.urandom(64)
        
        self.client_id = "b9387b2f8b6943bca874255624b5015e"
        self.client_secret = "99017979af3d4d3f94d13392e97586a5"
        self.client_uri = "http://localhost:8888/callback"
        self.scope = 'playlist-modify-public'
        self.cache_handler = FlaskSessionCacheHandler(session)
        self.sp_oauth = SpotifyOAuth(
            client_id=self.client_id,
            client_secret=self.client_secret,
            redirect_uri=self.client_uri,
            scope=self.scope,
            cache_handler=self.cache_handler,
            show_dialog=True
        )
        self.sp = None

        self.song = song

        self.playlists = []
        self.playlist_ids = []
        self.playlist_id = None
        self.authenticated = False


        self.app.add_url_rule('/', 'authenticate', self.authenticate)
        self.app.add_url_rule('/', 'home', self.home)
        self.app.add_url_rule('/callback', 'callback', self.callback)
        self.app.add_url_rule('/get_first_lyrics', 'get_first_lyrics', self.song.get_first_lyrics)
        self.app.add_url_rule('/get_playlist', 'get_playlist', self.get_playlist)
        self.app.add_url_rule('/add_song', 'add_song', self.add_song)
        self.app.add_url_rule('/logout', 'logout', self.logout)

    def authenticate(self):
        token_info = self.cache_handler.get_cached_token()
        if not token_info or not self.sp_oauth.validate_token(token_info):
            auth_url = self.sp_oauth.get_authorize_url()
            return redirect(auth_url)
        self.sp = Spotify(auth_manager=self.sp_oauth)
        self.authenticated = True
        redirect(url_for("logout"))

    def home(self):
       
        if not self.authenticated:
            return redirect(url_for('authenticate'))
        
        return redirect(url_for('get_playlist'))
        

    def callback(self):
        token_info = self.sp_oauth.get_access_token(request.args['code'])
        self.cache_handler.save_token_to_cache(token_info)
        self.sp = Spotify(auth_manager=self.sp_oauth)
        return redirect(url_for('get_playlist'))
    
    def get_first_lyrics(self):
        if not self.authenticated:
            return redirect(url_for('authenticate'))
        return self.song.get_first_lyrics(self.sp)
        

    def get_playlist(self):
        if not self.authenticated:
            return redirect(url_for('authenticate'))
        
        self.playlists = self.sp.current_user_playlists()
        playlist_names = [playlist['name'] for playlist in self.playlists['items']]
        playlist_ids = [playlist['id'] for playlist in self.playlists['items']]
        self.playlist_id = playlist_ids[playlist_names.index(self.song.playlist_name)]        
        
        return redirect(url_for('add_song'))

    def add_song(self):
        if not self.authenticated:
            return redirect(url_for('authenticate'))
        
        self.sp.playlist_add_items(self.playlist_id, [f"spotify:track:{self.song.get_song_id(self.sp)}"])
        return "Song added to playlist"
    
    def logout(self):
        session.clear()
        return redirect(url_for('home'))

    def run(self):
        self.app.run(debug=False, port=8888)

if __name__ == '__main__':
    artist = "King Von"
    track = "Took her to te O"
    playlist_name = "Practice Playlist"

    user_song = Song(track, artist, playlist_name)
    
    app = SpotifyApp(user_song)
    app.run()

