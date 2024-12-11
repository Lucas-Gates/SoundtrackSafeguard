import tkinter as tk
from TitleScreen import TitleScreen
import ctypes

def main():
    # Set the application ID
    app_id = 'com.yourcompany.soundtracksafeguard'
    ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(app_id)

    root = tk.Tk()
    root.title("Soundtrack Safeguard")
    root.iconbitmap("src\\title1.ico")  # Use an ICO file for the icon
    app = TitleScreen(root)  # noqa: F841
    root.mainloop()

if __name__ == "__main__":
    main()