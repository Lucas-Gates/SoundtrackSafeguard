import tkinter as tk
from src.SongInputUI import SongInputUI


def main():
    root = tk.Tk()
    app = SongInputUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()