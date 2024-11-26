import tkinter as tk
from SongInputUI import SongInputUI
from Settings import Settings

class TitleScreen:
    def __init__(self, root):
        self.root = root
        self.root.title("Spotify Song Adder")
        self.root.geometry("600x400")
        self.root.configure(bg="#f0f0f0")

        main_frame = tk.Frame(root, bg="#f0f0f0")
        main_frame.pack(padx=20, pady=20, fill="both", expand=True)

        title_label = tk.Label(main_frame, text="Soundtrack Safeguard", font=("Arial", 24, "bold"), bg="#f0f0f0")
        title_label.grid(row=0, column=0, columnspan=2, pady=50, sticky="nsew")

        start_button = tk.Button(main_frame, text="Start", font=("Arial", 16), command=self.start)
        start_button.grid(row=1, column=0, pady=20, sticky="e")

        settings_button = tk.Button(main_frame, text="Settings", font=("Arial", 16), command=self.settings)
        settings_button.grid(row=1, column=1, pady=20, sticky="w")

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