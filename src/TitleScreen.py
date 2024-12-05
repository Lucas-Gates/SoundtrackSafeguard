import tkinter as tk
from tkinter import PhotoImage
from SongInputUI import SongInputUI
from Settings import Settings
import os


class TitleScreen:
    def __init__(self, root):
        self.current_dir = os.path.join(os.getcwd())
        self.root = root
        self.root.title("Spotify Song Adder")
        self.root.geometry("600x400")
        self.bg_image = PhotoImage(file=os.getcwd() + "\\src\\Title4.png")
        self.canvas = tk.Canvas(root, width=600, height=400)
        self.canvas.pack(fill="both", expand=True)
        self.canvas.create_image(0, 0, image=self.bg_image, anchor="nw")

        button_width = 100
        button_spacing = 30
        total_width = 2 * button_width + button_spacing

        start_button = tk.Button(
            self.canvas,
            text="Start",
            font=("Arial", 16),
            command=self.start,
            bg="#f0f0f0",
            bd=0,
            width=10,
        )
        start_button_window = self.canvas.create_window(  # noqa: F841
            (600 - total_width) / 2, 350, anchor="nw", window=start_button
        )

        settings_button = tk.Button(
            self.canvas,
            text="Settings",
            font=("Arial", 16),
            command=self.settings,
            bg="#f0f0f0",
            bd=0,
            width=10,
        )
        settings_button_window = self.canvas.create_window(  # noqa: F841
            (600 - total_width) / 2 + button_width + button_spacing,
            350,
            anchor="nw",
            window=settings_button,
        )

    def start(self):
        self.root.destroy()
        root = tk.Tk()
        app = SongInputUI(root)  # noqa: F841
        root.mainloop()

    def settings(self):
        self.root.destroy()
        root = tk.Tk()
        app = Settings(root)  # noqa: F841
        root.mainloop()


if __name__ == "__main__":
    root = tk.Tk()
    app = TitleScreen(root)
    root.mainloop()
