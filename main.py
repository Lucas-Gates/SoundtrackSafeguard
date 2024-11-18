from OpenAI_app import get_user_input, check_song_explicitness
from Spotify_App import Song, SpotifyApp
import os

def main():
    playlist_name = input("Name of playlist: ")
    user_input = get_user_input()
    is_explicit = check_song_explicitness(user_input)
    if not is_explicit:
        song = Song(user_input[0], user_input[1], playlist_name)
        app = SpotifyApp(song)
        app.run()
        print("Song added to playlist.")
    else:
        print("Song is explicit. Cannot add to playlist.")

if __name__ == "__main__":
    main()  