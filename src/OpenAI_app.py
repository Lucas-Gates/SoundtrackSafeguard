from openai import OpenAI
from Song import Song

class OpenAI_app:
    def __init__(self, track="", artist=""):
        self.OPENAI_API_KEY = "REDACTED"
        self.client = OpenAI(api_key=self.OPENAI_API_KEY)
        self.track = track
        self.artist = artist
        self.song = Song(self.track, self.artist)   

    def check_song_explicitness(self) -> bool:
        response = self.client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": "You are given a song, artist, and the first lyrics. Determine if songs are explicit in meaning/words/innuendos/etc or is controversial. if no artist choose most popular. respond Yes/No.\n"
                }, 
                {
                    "role": "user",
                    "content": f"{self.track} by {self.artist}. Lyrics: {self.song.get_first_lyrics()}"
                }
            ],
            temperature=0,
            max_tokens=100,
            top_p=1,
            frequency_penalty=0,
            presence_penalty=0,
            response_format={
                "type": "text"
            },
            store=True
        )
        return response.choices[0].message.content == "Yes"
    

def main():
    openai_app = OpenAI_app("Juno", "Sabrina Carpenter")
    print(openai_app.check_song_explicitness())
        
if __name__ == "__main__":
    main()
