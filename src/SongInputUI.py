import json
from OpenAI_app import OpenAI_app
from Spotify_App import SpotifyApp
from Song import Song
import tkinter as tk
import threading
import webbrowser
import os
import time


class SongInputUI:
    def __init__(self, root):
        self.current_dir = os.path.join(os.getcwd(), "src/save_data.json")
        self.root = root
        self.root.title("Add Song to Playlist")
        self.root.geometry("600x400")
        self.root.configure(bg="#66ac74")

        main_frame = tk.Frame(root, bg="#66ac74")
        main_frame.pack(padx=20, pady=20, fill="both", expand=True)

        label = tk.Label(
            main_frame,
            text="Enter song details:",
            font=("Arial", 16, "bold"),
            bg="#66ac74",
        )
        label.grid(row=0, column=0, columnspan=2, pady=10)

        playlist_label = tk.Label(
            main_frame, text="Playlist Name:", font=("Arial", 12), bg="#66ac74"
        )
        playlist_label.grid(row=1, column=0, padx=10, pady=5, sticky="e")
        self.entry_playlist = tk.Entry(main_frame, width=40, font=("Arial", 12))
        self.entry_playlist.grid(row=1, column=1, padx=10, pady=5)

        song_label = tk.Label(
            main_frame, text="Song Title:", font=("Arial", 12), bg="#66ac74"
        )
        song_label.grid(row=2, column=0, padx=10, pady=5, sticky="e")
        self.entry_song = tk.Entry(main_frame, width=40, font=("Arial", 12))
        self.entry_song.grid(row=2, column=1, padx=10, pady=5)

        artist_label = tk.Label(
            main_frame, text="Artist Name:", font=("Arial", 12), bg="#66ac74"
        )
        artist_label.grid(row=3, column=0, padx=10, pady=5, sticky="e")
        self.entry_artist = tk.Entry(main_frame, width=40, font=("Arial", 12))
        self.entry_artist.grid(row=3, column=1, padx=10, pady=5)

        self.result_label = tk.Label(
            main_frame, text="", font=("Arial", 12), bg="#66ac74"
        )
        self.result_label.grid(row=5, column=0, columnspan=2, pady=10)

        self.auth_label = tk.Label(
            main_frame, text="", font=("Arial", 12), bg="#66ac74", fg="blue"
        )
        self.auth_label.grid(row=6, column=0, columnspan=2, pady=10)

        button_frame = tk.Frame(main_frame, bg="#66ac74")
        button_frame.grid(row=4, column=0, columnspan=2, pady=20)

        submit_button = tk.Button(
            button_frame,
            text="Submit",
            command=self.submit,
            font=("Arial", 12),
            bg="#4CAF50",
            fg="white",
        )
        submit_button.pack(side="left", padx=1)

        reset_button = tk.Button(
            button_frame,
            text="Reset",
            command=self.reset,
            font=("Arial", 12),
            bg="#f44336",
            fg="white",
        )
        reset_button.pack(side="left", padx=1)

        button_frame2 = tk.Frame(main_frame, bg="#66ac74")
        button_frame2.grid(row=7, column=0, columnspan=2, pady=10)

        save_button = tk.Button(
            button_frame2,
            text="Save Playlist",
            command=self.save_playlist,
            font=("Arial", 12),
            bg="#2196F3",
            fg="white",
        )
        save_button.pack(side="left", padx=5)

        back_button = tk.Button(
            button_frame2,
            text="Back to Title",
            command=self.back,
            font=("Arial", 12),
            bg="#ffaf9e",
            fg="white",
        )
        back_button.pack(side="left")

        self.previous_settings = {}

        try:
            with open(self.current_dir, "r") as json_file:
                data = json.load(json_file)
                self.previous_settings = data
                self.entry_playlist.insert(0, data.get("playlist_name", ""))
        except FileNotFoundError:
            pass
        except json.JSONDecodeError:
            pass

        self.song = Song("", "")

    def submit(self):
        self.result_label.config(text="Loading", fg="#eed202")
        self.root.update()
        for i in range(3):
            for j in range(3):
                time.sleep(0.5)
                self.result_label.config(text=f"Loading{"." * (j+1)}", fg="#eed202")
                self.root.update()

        artist = self.entry_artist.get()
        song = self.entry_song.get()
        playlist_name = self.entry_playlist.get()
        query = OpenAI_app(song, artist)
        is_explicit = query.check_song_explicitness()
        if not is_explicit:
            self.result_label.config(text="Song can be added to playlist.", fg="green")
            self.auth_label.config(
                text="Click here to authenticate", fg="blue", cursor="hand2"
            )
            self.auth_label.bind("<Button-1>", lambda e: self.open_auth_link())
            self.song.set_artist(artist.lower())
            self.song.set_track(song.lower())
            self.song.set_playlist_name(playlist_name)
            app = SpotifyApp(self.song)
            threading.Thread(target=app.run).start()
        else:
            self.result_label.config(
                text="Song is explicit. Cannot add to playlist.", fg="red"
            )
            self.auth_label.config(text="")

    def open_auth_link(self):
        webbrowser.open("http://127.0.0.1:8888/")

    def reset(self):
        self.entry_artist.delete(0, tk.END)
        self.entry_song.delete(0, tk.END)
        self.result_label.config(text="")
        self.auth_label.config(text="")

    def save_playlist(self):
        playlist_name = self.entry_playlist.get()
        self.previous_settings.update({"playlist_name": playlist_name})
        with open(self.current_dir, "w") as json_file:
            json.dump(self.previous_settings, json_file, indent=4)
        self.result_label.config(text="Playlist saved to JSON file.", fg="blue")

    def back(self):
        self.root.destroy()
        from TitleScreen import TitleScreen

        root = tk.Tk()
        app = TitleScreen(root)  # noqa: F841
        root.mainloop()


if __name__ == "__main__":
    root = tk.Tk()
    app = SongInputUI(root)
    root.mainloop()
