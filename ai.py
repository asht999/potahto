import os
from dotenv import load_dotenv
from google import genai


#load env variables from the .env file
load_dotenv()

#initialize the gemini client
client = genai.Client()

#how to call the api using fast model
#response = client.models.generate_content(model = "gemini-2.5-flash", contents = "message")
def query():
#collect input from assistant.py
    message = input()

#call api


#return to assistant.py for output