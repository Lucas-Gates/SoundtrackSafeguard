import requests
import bs4
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

class Song:
    def __init__(self, track, artist, playlist_name="Practice Playlist"):
        self.track = track
        self.artist = artist
        if playlist_name == "":
            self.playlist_name = "Practice Playlist"
        else:
            self.playlist_name = playlist_name

    def get_song_id(self, sp):
        results = sp.search(q=f"{self.track} {self.artist}", limit=1, type="track")
        song_id = results["tracks"]["items"][0]["id"]
        return song_id

    def get_first_lyrics(self):
        self.url = (
            "https://www.azlyrics.com/lyrics/"
            + self.artist.lower().replace(" ", "")
            + "/"
            + self.track.lower().replace(" ", "")
            + ".html"
        )
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3"
        }
        
        session = requests.Session()
        retry = Retry(connect=5, backoff_factor=0.5)
        adapter = HTTPAdapter(max_retries=retry)
        session.mount('https://', adapter)
        
        try:
            self.lyrics = session.get(self.url, headers=headers)
            self.lyrics.raise_for_status()
        except requests.exceptions.RequestException as e:
            return f"Error fetching lyrics: {e}"
        
        soup = bs4.BeautifulSoup(self.lyrics.text, "html.parser")
        lyrics_div = soup.find("div", class_=None, id=None)
        if lyrics_div:
            lyrics = "\n".join(
                lyrics_div.get_text(separator="\n").strip().split("\n")[:25]
            )
        else:
            return "Lyrics not found"

        lyrics = lyrics.replace("\n", " ")
        lyrics = lyrics.replace("  ", " ")

        return lyrics

    def get_track(self):
        return self.track

    def get_artist(self):
        return self.artist

    def __str__(self):
        return f"{self.track} by {self.artist}"

    def set_track(self, track):
        self.track = track

    def set_artist(self, artist):
        self.artist = artist

    def set_playlist_name(self, playlist_name):
        self.playlist_name = playlist_name


def main():
    song = Song("Dance Monkey", "Tones and I")
    print(song.get_first_lyrics())


if __name__ == "__main__":
    main()
