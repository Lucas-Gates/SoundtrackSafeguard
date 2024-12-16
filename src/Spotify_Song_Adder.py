import os
from flask import Flask, request, session, url_for, redirect
from spotipy import Spotify
from spotipy.oauth2 import SpotifyOAuth
from spotipy.cache_handler import FlaskSessionCacheHandler
from Song import Song


class SpotifyApp:
    def __init__(self, song=object, list_songs=[]):
        self.app = Flask(__name__)
        self.app.config["SECRET_KEY"] = os.urandom(64)

        self.client_id = "b9387b2f8b6943bca874255624b5015e"
        self.client_secret = "99017979af3d4d3f94d13392e97586a5"
        self.client_uri = "http://localhost:8888/callback"
        self.scope = "playlist-modify-public"
        self.cache_handler = FlaskSessionCacheHandler(session)
        self.sp_oauth = SpotifyOAuth(
            client_id=self.client_id,
            client_secret=self.client_secret,
            redirect_uri=self.client_uri,
            scope=self.scope,
            cache_handler=self.cache_handler,
            show_dialog=True,
        )
        self.sp = None

        self.song = song
        self.list_songs = list_songs

        self.playlists = []
        self.playlist_ids = []
        self.playlist_id = None
        self.authenticated = False
        
        if list_songs:
            self.bool_list = True
            self.app.add_url_rule("/", "home", self.home)
            self.app.add_url_rule("/authenticate", "authenticate", self.authenticate)
            self.app.add_url_rule("/callback", "callback", self.callback)
            self.app.add_url_rule("/get_playlist", "get_playlist", self.get_playlist)
            self.app.add_url_rule("/add_songs", "add_songs", self.add_song)
            self.app.add_url_rule("/logout", "logout", self.logout)
        else:
            self.bool_list = False
            self.app.add_url_rule("/", "home", self.home)
            self.app.add_url_rule("/authenticate", "authenticate", self.authenticate)
            self.app.add_url_rule("/callback", "callback", self.callback)
            self.app.add_url_rule("/get_playlist", "get_playlist", self.get_playlist)
            self.app.add_url_rule("/add_song", "add_song", self.add_song)
            self.app.add_url_rule("/logout", "logout", self.logout)

    def authenticate(self):
        token_info = self.cache_handler.get_cached_token()
        if not token_info or not self.sp_oauth.validate_token(token_info):
            auth_url = self.sp_oauth.get_authorize_url()
            return redirect(auth_url)
        self.sp = Spotify(auth_manager=self.sp_oauth)
        self.authenticated = True
        return redirect(url_for("home"))

    def home(self):
        if not self.authenticated:
            return redirect(url_for("authenticate"))

        return redirect(url_for("get_playlist"))

    def callback(self):
        token_info = self.sp_oauth.get_access_token(request.args["code"])
        self.cache_handler.save_token_to_cache(token_info)
        self.sp = Spotify(auth_manager=self.sp_oauth)
        return redirect(url_for("get_playlist"))

    # def get_first_lyrics(self):
    #     if not self.authenticated:
    #         return redirect(url_for('authenticate'))
    #     return self.song.get_first_lyrics(self.sp)

    def get_playlist(self):
        if not self.authenticated:
            return redirect(url_for("authenticate"))

        self.playlists = self.sp.current_user_playlists()
        playlist_names = [playlist["name"] for playlist in self.playlists["items"]]
        playlist_ids = [playlist["id"] for playlist in self.playlists["items"]]
        
        if self.bool_list:
            playlist_name = self.list_songs[0].playlist_name
        else:
            playlist_name = self.song.playlist_name

        if playlist_name in playlist_names:
            self.playlist_id = playlist_ids[playlist_names.index(playlist_name)]
            return redirect(url_for("add_song"))
        else:
            return f"Playlist '{playlist_name}' not found."

    
    def add_songs(self):
        if not self.authenticated:
            return redirect(url_for("authenticate"))

        track_uris = []
        for song in self.list_songs:
            track_id = song.get_song_id(self.sp)
            if track_id:
                track_uris.append(f"spotify:track:{track_id}")

        if track_uris:
            self.sp.playlist_add_items(self.playlist_id, track_uris)
            return f"The songs have been added to the playlist {self.song.playlist_name}.\nYou may now leave this page."
        else:
            return "No valid songs were found to add to the playlist."

    def add_song(self):
        if not self.authenticated:
            return redirect(url_for("authenticate"))

        self.sp.playlist_add_items(
            self.playlist_id, [f"spotify:track:{self.song.get_song_id(self.sp)}"]
        )
        return f"The song {self.song.track} by {self.song.artist} has been added to the playlist {self.song.playlist_name}.\nYou may now leave this page."

    def logout(self):
        session.clear()
        return redirect(url_for("home"))

    def run(self):
        self.app.run(debug=False, port=8888)

    def set_song(self, song):
        self.song = song


if __name__ == "__main__":
    artist = "King Von"
    track = "Took her to te O"
    playlist_name = "Practice Playlist"

    song1 = Song(track, artist, playlist_name)
    
    song2 = Song("The Box", "Roddy Ricch", playlist_name)
    
    

    app = SpotifyApp(list_songs=[song1, song2])
    # app = SpotifyApp(song=song1)
    app.run()
