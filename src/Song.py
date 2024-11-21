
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
    
    def get_first_lyrics(self): # We are using lyricsgenius to get the lyrics of the song
        lyrics = None
        return lyrics

    def get_track(self):
        return self.track
    
    def get_artist(self):
        return self.artist

    def __str__(self):
        return f"{self.track} by {self.artist}"