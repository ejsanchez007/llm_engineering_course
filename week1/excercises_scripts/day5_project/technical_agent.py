# imports
import os
from dotenv import load_dotenv
from openai import OpenAI

# constants
MODEL_GPT = 'gpt-6-luna'
MODEL_LLAMA = 'llama3.2'
LLAMA_URL = "http://127.0.0.1:11434/v1"


# set up environment
load_dotenv(override = True)
api_key = os.getenv('OPENAI_API_KEY')

print(f"""1.- {MODEL_GPT}
2.- {MODEL_LLAMA}
""")

option = int(input("Select a model: "))
question = input("Write your question: ")

if option == 1 :
    openai_client = OpenAI()
    model = MODEL_GPT
elif option == 2 :
    openai_client = OpenAI(base_url = LLAMA_URL, api_key = "llama")
    model = MODEL_LLAMA

system_prompt = """You're a python technical expert and instructor. Explain your answers using your 
teaching skills. Use tools like analogies, bullets points, tables and summaries."""

messages = [
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": question}
]

print(model)

response = openai_client.chat.completions.create(
    model = model,
    reasoning_effort = "none",
    messages = messages
)


result = response.choices[0].message.content

print(result)