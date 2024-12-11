import tkinter as tk
import json
import os

class Settings:
    def __init__(self, root):
        self.current_dir = os.path.join(os.getcwd(), "src/save_data.json")
        self.root = root
        self.root.title("Settings")
        self.root.geometry("800x400")  # Adjusted width to accommodate new input fields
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

        # Create a frame for the input fields and labels
        self.input_frame = tk.Frame(self.main_frame, bg="#66ac74")
        self.input_frame.pack(pady=10, anchor="e")

        self.whitelist_label = tk.Label(self.input_frame, text="Whitelist Song:", font=("Arial", 16), bg="#66ac74")
        self.whitelist_label.grid(row=0, column=0, padx=5, pady=5, sticky="e")

        self.whitelist_entry = tk.Entry(self.input_frame, font=("Arial", 16))
        self.whitelist_entry.grid(row=0, column=1, padx=5, pady=5, sticky="w")

        self.blacklist_artist_label = tk.Label(self.input_frame, text="Blacklist Artist:", font=("Arial", 16), bg="#66ac74")
        self.blacklist_artist_label.grid(row=1, column=0, padx=5, pady=5, sticky="e")

        self.blacklist_artist_entry = tk.Entry(self.input_frame, font=("Arial", 16))
        self.blacklist_artist_entry.grid(row=1, column=1, padx=5, pady=5, sticky="w")

        self.blacklist_song_label = tk.Label(self.input_frame, text="Blacklist Song:", font=("Arial", 16), bg="#66ac74")
        self.blacklist_song_label.grid(row=2, column=0, padx=5, pady=5, sticky="e")

        self.blacklist_song_entry = tk.Entry(self.input_frame, font=("Arial", 16))
        self.blacklist_song_entry.grid(row=2, column=1, padx=5, pady=5, sticky="w")

        self.save_button = tk.Button(self.main_frame, text="Save Settings", font=("Arial", 16), command=self.save_settings)
        self.save_button.pack(pady=10, anchor="e")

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
        except (FileNotFoundError, AttributeError, json.JSONDecodeError):
            pass

        # Bind the Return key to the save_input method
        self.whitelist_entry.bind("<Return>", self.save_input)
        self.blacklist_artist_entry.bind("<Return>", self.save_input)
        self.blacklist_song_entry.bind("<Return>", self.save_input)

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

    def save_input(self, event):
        whitelist_song = self.whitelist_entry.get()
        blacklist_artist = self.blacklist_artist_entry.get()
        blacklist_song = self.blacklist_song_entry.get()

        if whitelist_song:
            if "whitelisted_songs" not in self.previous_settings:
                self.previous_settings["whitelisted_songs"] = []
            self.previous_settings["whitelisted_songs"].append(whitelist_song)
        
        if blacklist_artist:
            if "blacklisted_artists" not in self.previous_settings:
                self.previous_settings["blacklisted_artists"] = []
            self.previous_settings["blacklisted_artists"].append(blacklist_artist)
        
        if blacklist_song:
            if "blacklisted_songs" not in self.previous_settings:
                self.previous_settings["blacklisted_songs"] = []
            self.previous_settings["blacklisted_songs"].append(blacklist_song)

        with open(self.current_dir, "w") as f:
            json.dump(self.previous_settings, f, indent=4)

        self.whitelist_entry.delete(0, tk.END)
        self.blacklist_artist_entry.delete(0, tk.END)
        self.blacklist_song_entry.delete(0, tk.END)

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
        root.iconbitmap("src\\title1.ico")
        app = TitleScreen(root)  # noqa: F841
        root.mainloop()

if __name__ == "__main__":
    root = tk.Tk()
    app = Settings(root)
    root.mainloop()