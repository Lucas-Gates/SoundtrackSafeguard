import openai

# Set up your OpenAI API key
openai.api_key = 'REDACTED_OPENAI_KEY'

def get_chatgpt_response(prompt):
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt}
        ],
        max_tokens=150
    )
    return response.choices[0].message['content'].strip()

if __name__ == "__main__":
    user_prompt = input("Enter your prompt for ChatGPT: ")
    response = get_chatgpt_response(user_prompt)
    print("ChatGPT response:", response)