import re
import lyricsgenius
import certifi
import requests

class Song:
    def __init__(self, track, artist, playlist_name="Practice Playlist"):
        self.LG_KEY = "zUX5HwmkBekFOtSyhp7yvp2qU6Tv30Ldg7Mah7pxI6oBjvfvfdM6bHwxMZV3hSR_x6ZCCnn4v6PiKb75R8NqVQ"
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
        LG = lyricsgenius.Genius(self.LG_KEY)
        LG._session.verify = False  # Disable SSL verification
    
        try:
            song = LG.search_song(self.track, self.artist)
            if song:
                lyrics = song.lyrics
                # Remove unwanted metadata and translations
                lyrics = re.sub(r'\[.*?\]', '', lyrics)
                lyrics = re.sub(r'\d+ ContributorsTranslations.*', '', lyrics)
                first_lyrics = "\n".join(lyrics.split("\n")[:10])
                return first_lyrics
            else:
                first_lyrics = "Sorry, we couldn't find the lyrics for this song."
                return first_lyrics
        except requests.exceptions.RequestException as e:
            return f"An error occurred: {e}"
        except requests.exceptions.JSONDecodeError:
            return "An error occurred: Invalid JSON response from Genius API"

    def get_track(self):
        return self.track
    
    def get_artist(self):
        return self.artist

    def __str__(self):
        return f"{self.track} by {self.artist}"
    
# def main():
#     song = Song("Not like us", "kendrick lamar")
#     print(song.get_first_lyrics())

# if __name__ == "__main__":
#     main()