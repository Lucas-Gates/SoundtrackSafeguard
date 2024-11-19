import tkinter as tk
from OpenAI_app import check_song_explicitness
from Spotify_App import Song, SpotifyApp

class SongInputUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Add Song to Playlist")
        self.root.geometry("600x300")  # Adjust the size of the window

        label = tk.Label(root, text="Enter song details:", font=("Arial", 14))
        label.grid(row=0, column=0, columnspan=2, pady=10)

        playlist_label = tk.Label(root, text="Playlist Name:", font=("Arial", 12))
        playlist_label.grid(row=1, column=0, padx=10, pady=5, sticky="e")
        self.entry_playlist = tk.Entry(root, width=40, font=("Arial", 12))
        self.entry_playlist.grid(row=1, column=1, padx=10, pady=5)

        song_label = tk.Label(root, text="Song Title:", font=("Arial", 12))
        song_label.grid(row=2, column=0, padx=10, pady=5, sticky="e")
        self.entry_song = tk.Entry(root, width=40, font=("Arial", 12))
        self.entry_song.grid(row=2, column=1, padx=10, pady=5)

        artist_label = tk.Label(root, text="Artist Name:", font=("Arial", 12))
        artist_label.grid(row=3, column=0, padx=10, pady=5, sticky="e")
        self.entry_artist = tk.Entry(root, width=40, font=("Arial", 12))
        self.entry_artist.grid(row=3, column=1, padx=10, pady=5)

        self.result_label = tk.Label(root, text="", font=("Arial", 12))
        self.result_label.grid(row=5, column=0, columnspan=2, pady=10)

        submit_button = tk.Button(root, text="Submit", command=self.submit, font=("Arial", 12))
        submit_button.grid(row=4, column=0, columnspan=2, pady=20)

    def submit(self):
        artist = self.entry_artist.get()
        song = self.entry_song.get()
        playlist_name = self.entry_playlist.get()
        user_input = (artist, song)
        is_explicit = check_song_explicitness(user_input)
        if not is_explicit:
            song = Song(artist, song, playlist_name)
            app = SpotifyApp(song)
            app.run()
            self.result_label.config(text="Song added to playlist.")
        else:
            self.result_label.config(text="Song is explicit. Cannot add to playlist.")

def main():
    root = tk.Tk()
    app = SongInputUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()