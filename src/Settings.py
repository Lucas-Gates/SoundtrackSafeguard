import tkinter as tk
import json
import os
from Icon import Icon

class Settings:
    def __init__(self, root):
        self.current_dir = os.path.join(os.getcwd(), "assets\\data\\save_data.json")
        self.root = root
        self.root.title("Settings")
        self.root.geometry("600x400")
        self.root.configure(bg="#66ac74")
        self.school_setting = "High School"

        self.main_frame = tk.Frame(root, bg="#66ac74")
        self.main_frame.pack(padx=20, pady=10, fill="both", expand=True)

        self.title_label = tk.Label(self.main_frame, text="Settings", font=("Arial", 24, "bold"), bg="#66ac74")
        self.title_label.pack(pady=10)

        self.high_school_button = tk.Button(self.main_frame, text="High School", font=("Arial", 16), bg="green", command=self.high_school)
        self.high_school_button.pack(pady=10, anchor="w")

        self.middle_school_button = tk.Button(self.main_frame, text="Middle School", font=("Arial", 16), command=self.middle_school)
        self.middle_school_button.pack(pady=10, anchor="w")

        self.elementary_school_button = tk.Button(self.main_frame, text="Elementary School", font=("Arial", 16), command=self.elementary_school)
        self.elementary_school_button.pack(pady=10, anchor="w")

        self.none_button = tk.Button(self.main_frame, text="None", font=("Arial", 16), command=self.none)
        self.none_button.pack(pady=10, anchor="w")

        self.input_frame = tk.Frame(self.main_frame, bg="#66ac74")
        self.input_frame.place(x=250, y=80)

        self.input_frame.columnconfigure(0, weight=1)
        self.input_frame.columnconfigure(1, weight=1)
        self.input_frame.columnconfigure(2, weight=1)

        self.whitelist_entry = tk.Entry(self.input_frame, font=("Arial", 16), width=18)
        self.whitelist_entry.grid(row=0, column=0, columnspan=2, padx=5, pady=5, sticky="ew")
        self.set_placeholder(self.whitelist_entry, "Whitelist Song")
        self.whitelist_button = tk.Button(self.input_frame, text="Remove", font=("Arial", 12), command=lambda: self.remove_input("whitelisted_songs", self.whitelist_entry, "Whitelist Song"))
        self.whitelist_button.grid(row=0, column=2, padx=5, pady=5, sticky="ew")

        self.blacklist_artist_entry = tk.Entry(self.input_frame, font=("Arial", 16), width=18)
        self.blacklist_artist_entry.grid(row=1, column=0, columnspan=2, padx=5, pady=5, sticky="ew")
        self.set_placeholder(self.blacklist_artist_entry, "Blacklist Artist")
        self.blacklist_artist_button = tk.Button(self.input_frame, text="Remove", font=("Arial", 12), command=lambda: self.remove_input("blacklisted_artists", self.blacklist_artist_entry, "Blacklist Artist"))
        self.blacklist_artist_button.grid(row=1, column=2, padx=5, pady=5, sticky="ew")

        self.blacklist_song_entry = tk.Entry(self.input_frame, font=("Arial", 16), width=18)
        self.blacklist_song_entry.grid(row=2, column=0, columnspan=2, padx=5, pady=5, sticky="ew")
        self.set_placeholder(self.blacklist_song_entry, "Blacklist Song")
        self.blacklist_song_button = tk.Button(self.input_frame, text="Remove", font=("Arial", 12), command=lambda: self.remove_input("blacklisted_songs", self.blacklist_song_entry, "Blacklist Song"))
        self.blacklist_song_button.grid(row=2, column=2, padx=5, pady=5, sticky="ew")

        self.blacklist_word_entry = tk.Entry(self.input_frame, font=("Arial", 16), width=18)
        self.blacklist_word_entry.grid(row=3, column=0, columnspan=2, padx=5, pady=5, sticky="ew")
        self.set_placeholder(self.blacklist_word_entry, "Blacklist Word")
        self.blacklist_word_button = tk.Button(self.input_frame, text="Remove", font=("Arial", 12), command=lambda: self.remove_input("blacklisted_words", self.blacklist_word_entry, "Blacklist Word"))
        self.blacklist_word_button.grid(row=3, column=2, padx=5, pady=5, sticky="ew")

        self.submit_button = tk.Button(self.input_frame, text="Add", font=("Arial", 12), bg="#4CAF50", fg="white", command=self.save_input, width=9)
        self.submit_button.grid(row=4, column=0, padx=5, pady=5, sticky="ew")

        self.view_settings_button = tk.Button(self.input_frame, text="View Settings", font=("Arial", 12), bg="#2196F3", fg="white", command=self.view_settings, width=9)
        self.view_settings_button.grid(row=4, column=1, padx=5, pady=5, sticky="ew")

        self.save_button = tk.Button(self.main_frame, text="Save Settings", font=("Arial", 16), command=self.save_settings)
        self.save_button.place(relx=0.5, rely=0.9, anchor="center")

        self.previous_settings = {}

        try:
            with open(self.current_dir, "r") as json_file:
                data = json.load(json_file)
                self.previous_settings = data
                self.school_setting = data.get("school_setting", "")
                if self.school_setting == "High School":
                    self.high_school()
                elif self.school_setting == "Middle School":
                    self.middle_school()
                elif self.school_setting == "Elementary School":
                    self.elementary_school()
                elif self.school_setting == "None":
                    self.none()
                self.whitelist_entry.insert(0, data.get("whitelist_song", ""))
                self.blacklist_artist_entry.insert(0, data.get("blacklist_artist", ""))
                self.blacklist_song_entry.insert(0, data.get("blacklist_song", ""))
                self.blacklist_word_entry.insert(0, data.get("blacklist_word", ""))
        except (FileNotFoundError, AttributeError, json.JSONDecodeError):
            pass

        self.whitelist_entry.bind("<Return>", self.save_input)
        self.blacklist_artist_entry.bind("<Return>", self.save_input)
        self.blacklist_song_entry.bind("<Return>", self.save_input)
        self.blacklist_word_entry.bind("<Return>", self.save_input)

    def set_placeholder(self, entry, placeholder):
        entry.insert(0, placeholder)
        entry.config(fg='grey')
        entry.bind("<FocusIn>", lambda event: self.clear_placeholder(event, placeholder))
        entry.bind("<FocusOut>", lambda event: self.add_placeholder(event.widget, placeholder))

    def clear_placeholder(self, event, placeholder):
        if event.widget.get() == placeholder:
            event.widget.delete(0, tk.END)
            event.widget.config(fg='black')

    def add_placeholder(self, widget, placeholder):
        if not widget.get():
            widget.insert(0, placeholder)
            widget.config(fg='grey')

    def reset_button_colors(self):
        self.high_school_button.configure(bg="SystemButtonFace")
        self.middle_school_button.configure(bg="SystemButtonFace")
        self.elementary_school_button.configure(bg="SystemButtonFace")
        self.none_button.configure(bg="SystemButtonFace")

    def high_school(self):
        self.reset_button_colors()
        self.high_school_button.configure(bg="green")
        self.school_setting = "High School"

    def middle_school(self):
        self.reset_button_colors()
        self.middle_school_button.configure(bg="green")
        self.school_setting = "Middle School"

    def elementary_school(self):
        self.reset_button_colors()
        self.elementary_school_button.configure(bg="green")
        self.school_setting = "Elementary School"

    def none(self):
        self.reset_button_colors()
        self.none_button.configure(bg="green")
        self.school_setting = "None"

    def save_input(self, event=None):
        whitelist_song = self.whitelist_entry.get()
        blacklist_artist = self.blacklist_artist_entry.get()
        blacklist_song = self.blacklist_song_entry.get()
        blacklist_word = self.blacklist_word_entry.get()

        if whitelist_song and whitelist_song != "Whitelist Song":
            if "whitelisted_songs" not in self.previous_settings:
                self.previous_settings["whitelisted_songs"] = []
            self.previous_settings["whitelisted_songs"].append(whitelist_song)
        
        if blacklist_artist and blacklist_artist != "Blacklist Artist":
            if "blacklisted_artists" not in self.previous_settings:
                self.previous_settings["blacklisted_artists"] = []
            self.previous_settings["blacklisted_artists"].append(blacklist_artist)
        
        if blacklist_song and blacklist_song != "Blacklist Song":
            if "blacklisted_songs" not in self.previous_settings:
                self.previous_settings["blacklisted_songs"] = []
            self.previous_settings["blacklisted_songs"].append(blacklist_song)
        
        if blacklist_word and blacklist_word != "Blacklist Word":
            if "blacklisted_words" not in self.previous_settings:
                self.previous_settings["blacklisted_words"] = []
            self.previous_settings["blacklisted_words"].append(blacklist_word)

        with open(self.current_dir, "w") as f:
            json.dump(self.previous_settings, f, indent=4)

        self.whitelist_entry.delete(0, tk.END)
        self.blacklist_artist_entry.delete(0, tk.END)
        self.blacklist_song_entry.delete(0, tk.END)
        self.blacklist_word_entry.delete(0, tk.END)
        self.add_placeholder(self.whitelist_entry, "Whitelist Song")
        self.add_placeholder(self.blacklist_artist_entry, "Blacklist Artist")
        self.add_placeholder(self.blacklist_song_entry, "Blacklist Song")
        self.add_placeholder(self.blacklist_word_entry, "Blacklist Word")

    def remove_input(self, key, entry, placeholder):
        value = entry.get()
        if value and value != placeholder:
            if key in self.previous_settings and value in self.previous_settings[key]:
                self.previous_settings[key].remove(value)
                with open(self.current_dir, "w") as f:
                    json.dump(self.previous_settings, f, indent=4)
            entry.delete(0, tk.END)
            self.add_placeholder(entry, placeholder)

    def save_settings(self):
        self.previous_settings.update({
            "school_setting": self.school_setting,
            "whitelisted_songs": self.previous_settings.get("whitelisted_songs", []),
            "blacklisted_artists": self.previous_settings.get("blacklisted_artists", []),
            "blacklisted_songs": self.previous_settings.get("blacklisted_songs", [])
        })
        with open(self.current_dir, "w") as f:
            json.dump(self.previous_settings, f, indent=4)
        self.root.destroy()
        from TitleScreen import TitleScreen
        root = tk.Tk()
        root.iconbitmap("assets\\title1.ico")
        app = TitleScreen(root)  # noqa: F841
        root.mainloop()

    def view_settings(self):
        view_window = tk.Toplevel(self.root)
        view_window.title("View Settings")
        view_window.geometry("400x300")
        view_window.configure(bg="#66ac74")

        try:
            with open(self.current_dir, "r") as json_file:
                data = json.load(json_file)
                settings_text = json.dumps(data, indent=4)
        except (FileNotFoundError, json.JSONDecodeError):
            settings_text = "No settings found or error reading settings."

        text_widget = tk.Text(view_window, wrap="word", font=("Arial", 12), bg="#f0f0f0")
        text_widget.insert("1.0", settings_text)
        text_widget.config(state="disabled")
        text_widget.pack(padx=10, pady=10, fill="both", expand=True)

if __name__ == "__main__":
    root = tk.Tk()
    icon = Icon(root, "assets\\title1.ico")
    icon.apply_icon() 
    app = Settings(root)
    root.mainloop()