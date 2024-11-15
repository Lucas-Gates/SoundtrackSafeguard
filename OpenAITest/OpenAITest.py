from openai import OpenAI

OPENAI_API_KEY = "REDACTED"
client = OpenAI(api_key=OPENAI_API_KEY)

def get_user_input():
    track = input("Please enter the song you would like to check: ")
    artist = input("Please enter the artist of the song: ")
    if artist == "":
        artist = "most popular"
    return f"'{track}' by {artist}"

def check_song_explicitness(user_input) -> bool:
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "Determine if songs are explicit in meaning/words. if no artist choose most popular. respond Yes/No\n"
            }, 
            {
                "role": "user",
                "content": user_input
            }
        ],
        temperature=0,
        max_tokens=100,
        top_p=1,
        frequency_penalty=0,
        presence_penalty=0,
        response_format={
            "type": "text"
        }
    )
    return response.choices[0].message.content == "Yes"

def main():
    user_input = get_user_input()
    is_explicit = check_song_explicitness(user_input)
    print(is_explicit)

if __name__ == "__main__":
    main()