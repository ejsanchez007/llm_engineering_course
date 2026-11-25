
import os
from urllib import response
from dotenv import load_dotenv
from openai import OpenAI

def create_message(content, role="user"):
    return {"role": role, "content": content}

def send_messages(new_messages):
    #print(new_messages)
    # Add the new message to the history and send all together
    messages.extend(new_messages)
    #print(messages)
    response = openai.chat.completions.create(
        model="gpt-6-luna",
        reasoning_effort="none",
        messages=messages
    )
    response_message = response.choices[0].message.content
    messages.append(create_message(response_message, role="assistant"))
    
    return response_message

# Load OPENAI_API_KEY from .env
load_dotenv(override=True)
api_key = os.getenv('OPENAI_API_KEY')

# Create the client instance
openai = OpenAI()

system_prompt = """You're a helpful assistant"""

messages = [
    {"role": "system", "content": system_prompt}
]

user_message = input("Enter a message to send to the assistant (or 'exit' to quit): ")

while user_message.lower() != "exit" :
    if user_message :
        response_message = send_messages([create_message(user_message)])
        print(f"ASSISTANT: {response_message}")
    else :
        print("Your message is empty, please try with a new one")

    user_message = input("Enter a message to send to the assistant (or 'exit' to quit): ")