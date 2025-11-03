#client.py
import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure with your Gemini API key
genai.configure(api_key=os.getenv('GEMINI_API_KEY'))

# Create a model
model = genai.GenerativeModel("gemini-1.5-flash")

# 🔑 Start a chat session
# start_chat(history=[]) keeps track of conversation automatically
chat = model.start_chat(history=[])

# Turn 1
response1 = chat.send_message("Hello, my name is Jarvis.")
print("Model:", response1.text)

# Turn 2 (model remembers Alex automatically)
response2 = chat.send_message("Do you remember my name?")
print("Model:", response2.text)

# Turn 3 (still remembers)
response3 = chat.send_message("Now tell me a joke using my name.")
print("Model:", response3.text)