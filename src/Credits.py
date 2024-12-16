import tkinter as tk
import json
from Icon import Icon

class Credits:
    def __init__(self, root):
        self.root = root
        self.root.title("Credits")
        self.root.geometry("850x400")

        self.credits = [
            "Soundtrack Safeguard Team: The Dream Team",
            "Lucas Gates: Co-Project Manager & CEO",
            "Deacon Campbell: Co-Project Manager & IGL",
            "Coleson Mott: Lead Programmer",
            "Justice Lugo: Beautiful Soup Expert",
            "Coleson Mott & Deacon Campbell: Idea Engineers",
            "Lucas Gates: UI Creator",
            "Coleson Mott: Audio Aficionado",
            "Deacon Campbell: AI Wrangler",
            "Lucas Gates: Tkinter Tinkerer",
            "Coleson Mott: Flask Architect",
            "Deacon Campbell & His Wrangled AI: Name Comer-Upper",
            "Coleson Mott & Deacon's AI: Logo Connoisseurs",
            "Lucas Gates: JSON Juggler",
            "Carson Calvert: Just a chill guy"
        ]

        self.canvas = tk.Canvas(self.root, width=600, height=360, bg="black")
        self.canvas.pack(side=tk.TOP, fill=tk.BOTH, expand=True)
        self.text_objects = []
        for i, line in enumerate(self.credits):
            text = self.canvas.create_text(425, 360 + i * 40, text=line, fill="white", font=("Arial", 24))
            self.text_objects.append(text)
        self.scroll_credits()
        self.button = tk.Button(self.root, text="Back", command=self.back, bg="#66ac74", fg="black", bd=0, font=("Arial", 16))
        self.button.pack(side=tk.BOTTOM, fill=tk.X)

    def scroll_credits(self):
        for text in self.text_objects:
            self.canvas.move(text, 0, -1)
            if self.canvas.coords(text)[1] < -20:
                self.canvas.move(text, 0, 360 + len(self.credits) * 40)
        self.root.after(20, self.scroll_credits)

    def back(self):
        self.root.destroy()
        from TitleScreen import TitleScreen
        root = tk.Tk()
        root.iconbitmap("src\\title1.ico")
        app = TitleScreen(root)
        root.mainloop()

if __name__ == "__main__":
    root = tk.Tk()
    icon = Icon(root, "src\\title1.ico")
    icon.apply_icon() 
    app = Credits(root)
    root.mainloop()