#main.py final code
import speech_recognition as sr
import pyttsx3
import webbrowser
import os
import string
import musicLibrary
from newsapi import NewsApiClient   # ✅ News API
import google.generativeai as genai  # ✅ Gemini AI
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# ✅ Initialize News API with your key
newsapi = NewsApiClient(api_key=os.getenv('NEWS_API_KEY'))

# ✅ Configure Gemini API with your API key
genai.configure(api_key=os.getenv('GEMINI_API_KEY'))

# Initialize recognizer
recognizer = sr.Recognizer()

def speak(text: str):
    """Convert text to speech and also print to console for debugging"""
    print(f"Jarvis says: {text}")
    try:
        local_engine = pyttsx3.init('sapi5')
        voices = local_engine.getProperty("voices")

        # Prefer female voice if available
        female_voice = None
        for v in voices:
            if "female" in v.name.lower() or "zira" in v.id.lower():
                female_voice = v
                break
        if female_voice:
            local_engine.setProperty("voice", female_voice.id)
        else:
            local_engine.setProperty("voice", voices[0].id)

        local_engine.setProperty("rate", 175)
        local_engine.setProperty("volume", 1.0)

        local_engine.say(text)
        local_engine.runAndWait()
        local_engine.stop()
    except Exception as e:
        print(f"TTS Error: {e}")

def clean_command(cmd):
    """Remove punctuation and extra spaces from recognized command"""
    return cmd.translate(str.maketrans("", "", string.punctuation)).strip()

def get_news():
    """Fetch and speak top headlines"""
    try:
        headlines = newsapi.get_top_headlines(language="en", country="us", page_size=5)
        if headlines["articles"]:
            speak("Here are the top news headlines.")
            for i, article in enumerate(headlines["articles"], start=1):
                title = article["title"]
                print(f"{i}. {title}")
                speak(title)
        else:
            speak("Sorry, I couldn't fetch the news right now.")
    except Exception as e:
        speak("There was an error fetching the news.")
        print(f"News API Error: {e}")

def genaiprocess(command: str):
    """Send a command/query to Gemini and return response"""
    try:
        # Initialize the model
        model = genai.GenerativeModel('gemini-pro')
        # Generate the response
        response = model.generate_content(command)
        return response.text
    except Exception as e:
        print(f"Gemini Error: {e}")
        return None

def processcommand(c):
    """Process recognized voice commands after wake word"""
    if "open youtube" in c:
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")

    elif "open google" in c:
        speak("Opening Google")
        webbrowser.open("https://google.com")

    elif "open chatgpt" in c:
        speak("Opening ChatGPT")
        webbrowser.open("https://chat.openai.com")

    elif "open facebook" in c:
        speak("Opening Facebook")
        webbrowser.open("https://facebook.com")

    elif "open whatsapp" in c:
        speak("Opening WhatsApp")
        try:
            os.startfile(r"C:\Users\Admin\Downloads\WhatsApp Installer.exe")
        except Exception:
            speak("Could not open desktop WhatsApp, opening WhatsApp Web instead")
            webbrowser.open("https://web.whatsapp.com")

    elif "open notepad" in c:
        speak("Opening Notepad")
        os.system("notepad")

    elif "open calculator" in c:
        speak("Opening Calculator")
        os.system("calc")

    elif c.lower().startswith("play"):
        try:
            song = c.lower().split(" ", 1)[1]
            if song in musicLibrary.music:
                link = musicLibrary.music[song]
                speak(f"Playing {song}")
                webbrowser.open(link)
            else:
                speak(f"{song} not found in library, searching on YouTube")
                query = song.replace(" ", "+")
                webbrowser.open(f"https://www.youtube.com/results?search_query={query}")
        except IndexError:
            speak("Please tell me which song to play.")

    elif "news" in c or "headlines" in c:
        get_news()

    elif "stop" in c or "exit" in c or "quit" in c:
        speak("Goodbye!")
        return False

    else:
        # 🚀 Default fallback: send to Gemini
        speak("Let me check with Gemini.")
        reply = genaiprocess(c)
        if reply:
            speak(reply)
        else:
            speak("Sorry, Gemini did not respond.")
    
    return True

if __name__ == "__main__":
    # ✅ Test speech engine first
    speak("Testing speech system. If you can hear this, Jarvis is ready.")
    speak("Initializing Jarvis.....")

    while True:
        try:
            with sr.Microphone() as source:
                print("Listening...")
                recognizer.adjust_for_ambient_noise(source)
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)

            print("Recognizing...")
            command = recognizer.recognize_google(audio)
            command = command.lower()
            command = clean_command(command)
            print(f"You said: {command}")

            if "stop" in command or "exit" in command or "quit" in command:
                speak("Goodbye!")
                break

            if "jarvis" in command:
                actual_command = clean_command(command.replace("jarvis", "")).strip()

                if command in ["hi jarvis", "hello jarvis"]:
                    speak("Hello, I am Jarvis, your assistant.")
                    continue
                elif actual_command == "":
                    speak("Yes")
                    continue
                else:
                    if not processcommand(actual_command):
                        break

        except sr.WaitTimeoutError:
            print("Listening timed out. Waiting again...")
        except sr.UnknownValueError:
            print("Sorry, I could not understand that.")
        except sr.RequestError as e:
            print(f"Could not request results; {e}")
        except Exception as e:
            print(f"Error: {e}")
