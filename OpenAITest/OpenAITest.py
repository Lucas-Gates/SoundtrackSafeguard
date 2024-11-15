from openai import OpenAI

OPENAI_API_KEY = "REDACTED"
client = OpenAI(api_key=OPENAI_API_KEY)

track = None
artist = None

def main():
    global track, artist
    track = input("Please enter the song you would like to check: ")
    aritst = input("Please enter the artist of the song (you can this leave blank): ")
    user_input = f"'{track}' by {aritst}"
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {
                "role": "system",
                "content": "You determine if songs are explicit. Response Yes/No\n"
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
    print(response.choices[0].message.content)

if __name__ == "__main__":
    main()