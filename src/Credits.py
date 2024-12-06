import tkinter as tk

root = tk.Tk()
root.title("Credits")
root.geometry("850x400")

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
    "Lucas Gates: Ticketmaster",
    "Carson Calvert: Just a chill guy"
]

canvas = tk.Canvas(root, width=600, height=360, bg="black")
canvas.pack(side=tk.TOP, fill=tk.BOTH, expand=True)

text_objects = []
for i, line in enumerate(credits):
    text = canvas.create_text(425, 360 + i * 40, text=line, fill="white", font=("Arial", 24))
    text_objects.append(text)

def scroll_credits():
    for text in text_objects:
        canvas.move(text, 0, -1)
        if canvas.coords(text)[1] < -20:
            canvas.move(text, 0, 360 + len(credits) * 40)
    root.after(20, scroll_credits)

scroll_credits()

button = tk.Button(root, text="Back", command=root.quit, bg="#66ac74", fg="black", bd=0, font=("Arial", 16))
button.pack(side=tk.BOTTOM, fill=tk.X)

root.mainloop()