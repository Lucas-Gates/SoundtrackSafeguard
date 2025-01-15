import tkinter as tk
import sys
import os
from TitleScreen import TitleScreen
from Icon import Icon

def main():
    app_id = 'com.yourcompany.soundtracksafeguard'
    if sys.platform == "win32":
        import ctypes
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(app_id)
    root = tk.Tk()
    root.title("Soundtrack Safeguard")
    icon_path = os.path.join("assets", "title1.ico")
    icon = Icon(root, icon_path)
    icon.apply_icon() 
    app = TitleScreen(root)  
    root.mainloop()

if __name__ == "__main__":
    main()