from openai import OpenAI
from Song import Song
import json
import os
import pickle
import logging
import time
import random

class OpenAI_app:
    def __init__(self, track="", artist="", setting=""):
        self.OPENAI_API_KEY = "REDACTED"
        self.client = OpenAI(api_key=self.OPENAI_API_KEY)
        self.track = track
        self.artist = artist
        self.song = Song(self.track, self.artist)
        current_dir = os.path.join(os.getcwd())
        
        
        
        
        try:
            with open(f"{current_dir}\\src\\save_data.json", "r") as file:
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
        
        self.cache_dir = f"{current_dir}\\assets\\data\\cache.p"
        try:
            self.cache = pickle.load(open(self.cache_dir, "rb"))
        except Exception:
            self.cache = {}
        
    
    def save_cache(self):
        try:
            time.sleep(random.random() * 2)
            with open(self.cache_dir, 'wb') as cache_file:
                pickle.dump(self.cache, cache_file)
        except Exception as e:
            logging.error(f"Error saving cache: {e}")

            
    def check_song_explicitness(self) -> bool:
        if f"{self.song.get_track()}_{self.song.get_artist()}".lower() in self.cache:
            print("Penis")
            if any(word in self.cache[f"{self.song.get_track()}_{self.song.get_artist()}".lower()][1] for word in self.blacklisted_words):
                return True
            return self.cache[f"{self.song.get_track()}_{self.song.get_artist()}".lower()][0]
        
        self.lyrics = self.song.get_first_lyrics()
        if not self.content:
            return False
        if self.song.get_artist().lower() in self.blacklisted_artists:
            return True
        if self.song.get_track().lower() in self.blacklisted_songs:
            return True
        if any(word in self.lyrics.lower() for word in self.blacklisted_words):
            return True
        
        
        
        response = self.client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": self.content},
                {
                    "role": "user",
                    "content": f"{self.track} by {self.artist}. Lyrics: {self.lyrics}",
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

        self.cache[f"{self.song.get_track()}_{self.song.get_artist()}".lower()] = [response.choices[0].message.content.strip().lower() == "yes", self.lyrics]
        
        self.save_cache()
        
        return response.choices[0].message.content.strip().lower() == "yes"


def main():
    openai_app = OpenAI_app("bed chem", "sabrina carpenter", "none")
    print(openai_app.check_song_explicitness())


if __name__ == "__main__":
    main()
