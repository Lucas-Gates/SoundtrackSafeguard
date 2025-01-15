from openai import OpenAI
from Song import Song
import json
import os
import sqlite3
import time
import sys
import random

class OpenAI_app:
    def __init__(self, track="", artist="", setting=""):
        self.OPENAI_API_KEY = "REDACTED"
        self.client = OpenAI(api_key=self.OPENAI_API_KEY)
        self.track = track
        self.artist = artist
        self.song = Song(self.track, self.artist)
        current_dir = os.path.join(os.getcwd())
        
        
        
        if sys.platform == "win32":
            try:
                with open(f"{current_dir}\\assets\\data\\save_data.json", "r") as file:
                    data = json.load(file)
                    self.setting = data["school_setting"]
                    self.whitelisted_songs = data["whitelisted_songs"]
                    self.blacklisted_songs = data["blacklisted_songs"]
                    self.blacklisted_artists = data["blacklisted_artists"]
                    self.blacklisted_words = data["blacklisted_words"]
            except FileNotFoundError:
                self.setting = setting
            except json.JSONDecodeError:
                self.setting = setting
        else:
            try:
                with open(f"{current_dir}/src/save_data.json", "r") as file:
                    data = json.load(file)
                    self.setting = data["school_setting"]
                    self.whitelisted_songs = data["whitelisted_songs"]
                    self.blacklisted_songs = data["blacklisted_songs"]
                    self.blacklisted_artists = data["blacklisted_artists"]
                    self.blacklisted_words = data["blacklisted_words"]
            except FileNotFoundError:
                self.setting = setting
            except json.JSONDecodeError:
                self.setting = setting

            
        self.content = None
        
        match self.setting:
            case "Elementary School":
                self.content = "You are given a song, artist, and the first lyrics. Determine if songs are explicit in meaning/words/innuendos/etc or is controversial for an elementary environment. if no artist choose most popular. respond Yes/No."
            case "Middle School":
                self.content = "You are given a song, artist, and the first lyrics. Determine if songs are explicit in meaning/words/innuendos/etc or is controversial for a middle school environment. if no artist choose most popular. respond Yes/No."
            case "High School":
                self.content = "You are given a song, artist, and the first lyrics. Determine if songs are explicit in meaning/words/innuendos/etc or is controversial for a high school environment. if no artist choose most popular. respond Yes/No."
            case "None":
                self.content = None
            case _:
                self.content = "You are given a song, artist, and the first lyrics. Determine if songs are explicit in meaning/words/innuendos/etc or is controversial for a high school environment. if no artist choose most popular. respond Yes/No."

        if self.song.get_track() in self.whitelisted_songs:
            self.content = None
        if sys.platform == "win32":
            self.db_path = f"{current_dir}\\assets\\data\\cache.db"
        else:
            self.db_path = f"{current_dir}/assets/data/cache.db"
        
        self.connection = sqlite3.connect(self.db_path)
        self.cursor = self.connection.cursor()
        self.create_cache_table()

        # Add the new column if it doesn't exist
        try:
            self.cursor.execute('ALTER TABLE song_cache ADD COLUMN restriction_level TEXT')
            self.connection.commit()
        except sqlite3.OperationalError:
            # Column already exists
            pass

        # Update existing rows to set restriction_level to "High School"
        # self.cursor.execute('UPDATE song_cache SET restriction_level = "High School" WHERE restriction_level IS NULL')
        self.connection.commit()
        

    def create_cache_table(self):
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS song_cache (
                track_artist TEXT PRIMARY KEY,
                is_explicit BOOLEAN,
                lyrics TEXT,
                restriction_level TEXT
            )
        ''')
        self.connection.commit()
        
    def is_allowed(self, restriction_level):
        levels = ["Elementary School", "Middle School", "High School"]
        current_level_index = levels.index(self.setting)
        song_level_index = levels.index(restriction_level)
        return song_level_index >= current_level_index
            
            
    def check_song_explicitness(self) -> bool:
        if self.content is None:
            return False


        if self.song.get_track() in self.whitelisted_songs:
            return False
        
        if self.song.get_artist().lower() in self.blacklisted_artists:
            return True
        if self.song.get_track().lower() in self.blacklisted_songs:
            return True
        
            
        track_artist = f"{self.song.get_track()}_{self.song.get_artist()}".lower()
        self.cursor.execute('SELECT is_explicit, lyrics, restriction_level FROM song_cache WHERE track_artist = ?', (track_artist,))
        row = self.cursor.fetchone()

        if row:
            is_explicit, cached_lyrics, restriction_level = row
            if any(word in cached_lyrics for word in self.blacklisted_words):
                return True
            if restriction_level == "Middle School" and self.setting == "High School":
                pass
            elif restriction_level == "Elementary School" and (self.setting == "Middle School" or self.setting == "High School"):
                pass
            else:
                print("Loaded.")
                return is_explicit

        print("Not loaded.")
        self.lyrics = self.song.get_first_lyrics()
        
        if any(word in self.lyrics for word in self.blacklisted_words):
            return True

        response = self.client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": self.content},
                {
                    "role": "user",
                    "content": f"{self.song.get_track()} by {self.song.get_artist()}. Lyrics: {self.lyrics}",
                },
            ],
            temperature=0,
            max_tokens=100,
            top_p=1,
            frequency_penalty=0,
            presence_penalty=0,
            response_format={"type": "text"},
            store=True,
        )

        is_explicit = response.choices[0].message.content.strip().lower() == "yes"
        # print(is_explicit)
        self.cursor.execute('INSERT OR REPLACE INTO song_cache (track_artist, is_explicit, lyrics, restriction_level) VALUES (?, ?, ?, ?)',
                            (track_artist, is_explicit, self.lyrics, self.setting))
        self.connection.commit()
        time.sleep(random.random() * 2)
        self.connection.close()
        return is_explicit


def main():
    openai_app = OpenAI_app("because i liked a boy", "sabrina carpenter", "High School")
    print(openai_app.check_song_explicitness())


if __name__ == "__main__":
    main()
