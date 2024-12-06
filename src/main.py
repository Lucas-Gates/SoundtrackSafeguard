import tkinter as tk
from TitleScreen import TitleScreen

def main():
    root = tk.Tk()
    app = TitleScreen(root)  
    root.mainloop()

if __name__ == "__main__":
    main()