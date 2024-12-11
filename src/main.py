import tkinter as tk
from TitleScreen import TitleScreen
import ctypes

def main():
    app_id = 'com.yourcompany.soundtracksafeguard'
    ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(app_id)

    root = tk.Tk()
    root.title("Soundtrack Safeguard")
    app = TitleScreen(root)  
    root.mainloop()

if __name__ == "__main__":
    main()