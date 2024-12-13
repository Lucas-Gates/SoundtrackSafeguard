import tkinter as tk

class Icon:
    def __init__(self, root, icon_path):
        self.root = root
        self.icon_path = icon_path

    def apply_icon(self):
        self.root.iconbitmap(self.icon_path)

