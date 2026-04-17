# main.py
import openai
from config import OPENAI_API_KEY
from audio_utils import listen_to_user
from speak_utils import speak_text

openai.api_key = OPENAI_API_KEY

def chatgpt_response(prompt):
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",  # You can change to gpt-3.5-turbo if needed
            messages=[{"role": "user", "content": prompt}]
        )
        return response['choices'][0]['message']['content'].strip()
    except Exception as e:
        return f"Error: {e}"

if __name__ == "__main__":
    while True:
        user_input = listen_to_user()
        print("🗣️ You said:", user_input)
        reply = chatgpt_response(user_input)
        print("🤖 Assistant:", reply)
        speak_text(reply)

