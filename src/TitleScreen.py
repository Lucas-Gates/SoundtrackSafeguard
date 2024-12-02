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
        self.bg_image = PhotoImage(file=os.getcwd() + "\\src\\Title.png")  
        self.canvas = tk.Canvas(root, width=600, height=400)
        self.canvas.pack(fill="both", expand=True)
        self.canvas.create_image(0, 0, image=self.bg_image, anchor="nw")

        main_frame = tk.Frame(self.canvas, bg="#f0f0f0", bd=2, relief="ridge")
        main_frame.place(relx=0.5, rely=0.5, anchor="center")

        title_label = tk.Label(main_frame, text="Soundtrack Safeguard", font=("Arial", 24, "bold"), bg="#f0f0f0")
        title_label.grid(row=0, column=0, columnspan=2, pady=20, padx=20, sticky="nsew")

        start_button = tk.Button(main_frame, text="Start", font=("Arial", 16), command=self.start)
        start_button.grid(row=1, column=0, pady=10, padx=10, sticky="e")

        settings_button = tk.Button(main_frame, text="Settings", font=("Arial", 16), command=self.settings)
        settings_button.grid(row=1, column=1, pady=10, padx=10, sticky="w")

        main_frame.grid_rowconfigure(0, weight=1)
        main_frame.grid_rowconfigure(1, weight=1)
        main_frame.grid_columnconfigure(0, weight=1)
        main_frame.grid_columnconfigure(1, weight=1)

    def start(self):
        self.root.destroy()
        root = tk.Tk()
        app = SongInputUI(root)
        root.mainloop()

    def settings(self):
        self.root.destroy()
        root = tk.Tk()
        app = Settings(root)
        root.mainloop()

if __name__ == "__main__":
    root = tk.Tk()
    app = TitleScreen(root)
    root.mainloop()