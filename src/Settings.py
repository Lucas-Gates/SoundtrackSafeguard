import tkinter as tk

class Settings:
    def __init__(self, root):
        self.root = root
        self.root.title("Settings")
        self.root.geometry("600x400")
        self.root.configure(bg="#f0f0f0")

        self.main_frame = tk.Frame(root, bg="#f0f0f0")
        self.main_frame.pack(padx=20, pady=20, fill="both", expand=True)

        self.title_label = tk.Label(self.main_frame, text="Settings", font=("Arial", 24, "bold"), bg="#f0f0f0")
        self.title_label.pack(pady=20)

        self.high_school_button = tk.Button(self.main_frame, text="High School", font=("Arial", 16), bg="green", command=self.high_school_settings)
        self.high_school_button.pack(pady=10)

        self.middle_school_button = tk.Button(self.main_frame, text="Middle School", font=("Arial", 16), command=self.middle_school_settings)
        self.middle_school_button.pack(pady=10)

        self.elementary_school_button = tk.Button(self.main_frame, text="Elementary School", font=("Arial", 16), command=self.elementary_school_settings)
        self.elementary_school_button.pack(pady=10)

        self.none_button = tk.Button(self.main_frame, text="None", font=("Arial", 16), command=self.none_settings)
        self.none_button.pack(pady=10)

        self.back_button = tk.Button(self.main_frame, text="Back to Title", font=("Arial", 16), command=self.back_to_title)
        self.back_button.pack(pady=10)

    def high_school_settings(self):
        print("High School settings clicked")

    def middle_school_settings(self):
        print("Middle School settings clicked")

    def elementary_school_settings(self):
        print("Elementary School settings clicked")

    def none_settings(self):
        print("None settings clicked")

    def back_to_title(self):
        print("Back to Title clicked")

if __name__ == "__main__":
    root = tk.Tk()
    app = Settings(root)
    root.mainloop()