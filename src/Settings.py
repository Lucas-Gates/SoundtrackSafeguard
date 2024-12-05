import tkinter as tk
import json
import os


class Settings:
    def __init__(self, root):
        self.current_dir = os.path.join(os.getcwd(), "src/save_data.json")
        self.root = root
        self.root.title("Settings")
        self.root.geometry("600x400")
        self.root.configure(bg="#66ac74")
        self.school_setting = "High School"

        self.main_frame = tk.Frame(root, bg="#66ac74")
        self.main_frame.pack(padx=20, pady=10, fill="both", expand=True)

        self.title_label = tk.Label(
            self.main_frame, text="Settings", font=("Arial", 24, "bold"), bg="#66ac74"
        )
        self.title_label.pack(pady=10)

        self.high_school_button = tk.Button(
            self.main_frame,
            text="High School",
            font=("Arial", 16),
            bg="green",
            command=self.high_school,
        )
        self.high_school_button.pack(pady=10, anchor="w")

        self.middle_school_button = tk.Button(
            self.main_frame,
            text="Middle School",
            font=("Arial", 16),
            command=self.middle_school,
        )
        self.middle_school_button.pack(pady=10, anchor="w")

        self.elementary_school_button = tk.Button(
            self.main_frame,
            text="Elementary School",
            font=("Arial", 16),
            command=self.elementary_school,
        )
        self.elementary_school_button.pack(pady=10, anchor="w")

        self.none_button = tk.Button(
            self.main_frame, text="None", font=("Arial", 16), command=self.none
        )
        self.none_button.pack(pady=10, anchor="w")

        self.back_button = tk.Button(
            self.main_frame,
            text="Save Settings",
            font=("Arial", 16),
            command=self.save_settings,
        )
        self.back_button.pack(pady=10)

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
        except FileNotFoundError:
            pass
        except AttributeError:
            pass
        except json.JSONDecodeError:
            pass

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

    def save_settings(self):
        self.previous_settings.update({"school_setting": self.school_setting})
        with open(self.current_dir, "w") as f:
            json.dump(self.previous_settings, f, indent=4)
        self.root.destroy()
        from TitleScreen import TitleScreen

        root = tk.Tk()
        app = TitleScreen(root)  # noqa: F841
        root.mainloop()


if __name__ == "__main__":
    root = tk.Tk()
    app = Settings(root)
    root.mainloop()
