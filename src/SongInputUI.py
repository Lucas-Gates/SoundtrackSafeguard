from OpenAI_app import check_song_explicitness
from Spotify_App import Song, SpotifyApp
import tkinter as tk

class SongInputUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Add Song to Playlist")
        self.root.geometry("600x350")  # Adjust the size of the window
        self.root.configure(bg="#f0f0f0")  # Set background color

        # Main frame
        main_frame = tk.Frame(root, bg="#f0f0f0")
        main_frame.pack(padx=20, pady=20, fill="both", expand=True)

        label = tk.Label(main_frame, text="Enter song details:", font=("Arial", 16, "bold"), bg="#f0f0f0")
        label.grid(row=0, column=0, columnspan=2, pady=10)

        playlist_label = tk.Label(main_frame, text="Playlist Name:", font=("Arial", 12), bg="#f0f0f0")
        playlist_label.grid(row=1, column=0, padx=10, pady=5, sticky="e")
        self.entry_playlist = tk.Entry(main_frame, width=40, font=("Arial", 12))
        self.entry_playlist.grid(row=1, column=1, padx=10, pady=5)

        song_label = tk.Label(main_frame, text="Song Title:", font=("Arial", 12), bg="#f0f0f0")
        song_label.grid(row=2, column=0, padx=10, pady=5, sticky="e")
        self.entry_song = tk.Entry(main_frame, width=40, font=("Arial", 12))
        self.entry_song.grid(row=2, column=1, padx=10, pady=5)

        artist_label = tk.Label(main_frame, text="Artist Name:", font=("Arial", 12), bg="#f0f0f0")
        artist_label.grid(row=3, column=0, padx=10, pady=5, sticky="e")
        self.entry_artist = tk.Entry(main_frame, width=40, font=("Arial", 12))
        self.entry_artist.grid(row=3, column=1, padx=10, pady=5)

        self.result_label = tk.Label(main_frame, text="", font=("Arial", 12), bg="#f0f0f0", fg="red")
        self.result_label.grid(row=5, column=0, columnspan=2, pady=10)

        submit_button = tk.Button(main_frame, text="Submit", command=self.submit, font=("Arial", 12), bg="#4CAF50", fg="white")
        submit_button.grid(row=4, column=0, columnspan=2, pady=20)

    def submit(self):
        artist = self.entry_artist.get()
        song = self.entry_song.get()
        playlist_name = self.entry_playlist.get()
        user_input = (artist, song)
        is_explicit = check_song_explicitness(user_input)
        if not is_explicit:
            self.result_label.config(text="Song added to playlist.", fg="green")
            song = Song(artist, song, playlist_name)
            app = SpotifyApp(song)
            app.run()
            
        else:
            self.result_label.config(text="Song is explicit. Cannot add to playlist.", fg="red")

if __name__ == "__main__":
    root = tk.Tk()
    app = SongInputUI(root)
    root.mainloop()