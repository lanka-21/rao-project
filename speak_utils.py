# speak_utils.py
import pyttsx3

def speak_text(text):
    engine = pyttsx3.init()
    engine.setProperty("rate", 170)  # Speed of speech
    engine.setProperty("volume", 1.0)
    engine.say(text)
    engine.runAndWait()

