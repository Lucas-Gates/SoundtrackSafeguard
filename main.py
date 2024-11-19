from OpenAI_app import check_song_explicitness
from Spotify_App import Song, SpotifyApp
import tkinter as tk

def main():
    root = tk.Tk()
    root.title("Add Song to Playlist")
    root.geometry("500x400")

    label = tk.Label(root, text="Enter song details:", font=("Arial", 14))
    label.pack(pady=10)

    entry_playlist = tk.Entry(root, width=50, font=("Arial", 12))
    entry_playlist.pack(pady=5)
    entry_playlist.insert(0, "Playlist Name")

    entry_artist = tk.Entry(root, width=50, font=("Arial", 12))
    entry_artist.pack(pady=5)
    entry_artist.insert(0, "Artist Name")

    entry_song = tk.Entry(root, width=50, font=("Arial", 12))
    entry_song.pack(pady=5)
    entry_song.insert(0, "Song Title")

    def submit():
        artist = entry_artist.get()
        song = entry_song.get()
        playlist_name = entry_playlist.get()
        user_input = (artist, song)
        is_explicit = check_song_explicitness(user_input)
        if not is_explicit:
            song = Song(artist, song, playlist_name)
            app = SpotifyApp(song)
            app.run()
            print("Song added to playlist.")
        else:
            print("Song is explicit. Cannot add to playlist.")

    submit_button = tk.Button(root, text="Submit", command=submit, font=("Arial", 12))
    submit_button.pack(pady=20)

    root.mainloop()

if __name__ == "__main__":
    main()