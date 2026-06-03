#import openai
import os
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))


def chat():
    print("Welcome to the OpenAI Chatbot! Type 'exit' to quit.")
    while True:
        user_input = input("You: ")
        if user_input.lower() == 'exit':
            print("Goodbye!")
            break
        try:
            response = client.chat.completions.create(
                model="gpt-5",
                messages=[
                    {"role": "user", "content": user_input }
                ]
            )
            print(response.choices[0].message.content)
        except Exception as e:
            print("Error:", e)

if __name__ == "__main__":
    chat()