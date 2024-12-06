import tkinter as tk

root = tk.Tk()
root.title("Credits")
root.geometry("800x600")

credits = [
    "Lucas Gates: Project Manager",
    "Coleson Mott: Lead Programmer",
    "Deacon Campbell: Co-Programmer",
    "Justice Lugo: Beautiful Soup Expert",
    "Coleson Mott & Deacon Campbell: Idea Engineers",
    "Lucas Gates: UI Creator",
    "Coleson Mott: Audio Aficionado",
    "Deacon Campbell: AI Wrangler",
    "Lucas Gates: Tkinter Tinkerer",
    "Coleson Mott: Flask Architect",
    "Deacon Campbell & His Wrangled AI: Name Comer-Upper",
    "Coleson Mott & Deacon's AI: Logo Connoisseurs",
    "Lucas Gates: Ticket Birth-Master",
    "Carson Calvert: Just a chill guy"
]

canvas = tk.Canvas(root, width=800, height=600, bg="black")
canvas.pack()

text_objects = []
for i, line in enumerate(credits):
    text = canvas.create_text(400, 600 + i * 40, text=line, fill="white", font=("Helvetica", 24))
    text_objects.append(text)

def scroll_credits():
    for text in text_objects:
        canvas.move(text, 0, -1)
        if canvas.coords(text)[1] < -20:
            canvas.move(text, 0, 600 + len(credits) * 40)
    root.after(20, scroll_credits)

scroll_credits()

root.mainloop()
