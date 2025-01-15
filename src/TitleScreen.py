import tkinter as tk
from tkinter import PhotoImage
from SongInputUI import SongInputUI
from Settings import Settings
from Credits import Credits
import os
import sys
from Icon import Icon

class TitleScreen(Icon):
    def __init__(self, root):
        self.title1_path = os.path.join("assets", "title1.ico")
        self.title4_path = os.path.join("assets", "Title4.png")
        super().__init__(root, self.title1_path)
        self.current_dir = os.path.join(os.getcwd())
        self.root = root
        self.root.title("Soundtrack Safeguard") 
        self.root.geometry("600x400")
        if sys.platform == "win32":
            self.bg_image = PhotoImage(file=os.getcwd() + "\\" + self.title4_path)
        else:
            self.bg_image = PhotoImage(file=os.getcwd() + "/" + self.title4_path)
        self.canvas = tk.Canvas(root, width=600, height=400)
        self.canvas.pack(fill="both", expand=True)
        self.canvas.create_image(0, 0, image=self.bg_image, anchor="nw")

        button_width, button_spacing, total_width = 100, 30, 360
        start_x = (600 - total_width) / 2

        credits_button = tk.Button(self.canvas, text="Credits", font=("Arial", 16), command=self.credits, bg="#f0f0f0", bd=0, width=10)
        self.canvas.create_window(start_x, 350, anchor="nw", window=credits_button)

        start_button = tk.Button(self.canvas, text="Start", font=("Arial", 16), command=self.start, bg="#f0f0f0", bd=0, width=10)
        self.canvas.create_window(start_x + button_width + button_spacing, 350, anchor="nw", window=start_button)

        settings_button = tk.Button(self.canvas, text="Settings", font=("Arial", 16), command=self.settings, bg="#f0f0f0", bd=0, width=10)
        self.canvas.create_window(start_x + 2 * (button_width + button_spacing), 350, anchor="nw", window=settings_button)


    def start(self):
        self.root.destroy()
        root = tk.Tk()
        root.iconbitmap(self.title1_path)
        app = SongInputUI(root)  # noqa: F841

        root.mainloop()

    def settings(self):
        self.root.destroy()
        root = tk.Tk()
        root.iconbitmap(self.title1_path)
        app = Settings(root)  # noqa: F841
        root.mainloop()

    def credits(self):
        self.root.destroy()
        root = tk.Tk()
        root.iconbitmap(self.title1_path)
        app = Credits(root)  # noqa: F841
        root.mainloop()

if __name__ == "__main__":
    root = tk.Tk()
    icon = Icon(root, os.path.join("assets", "title1.ico"))
    icon.apply_icon() 
    app = TitleScreen(root)
    root.mainloop()