import speech_recognition as sr
import webbrowser as wb
import pyttsx3 as py
import whisper
import tempfile
import torch
import warnings

recognizer = sr.Recognizer()
ttsx = py.init()

# Suppress the FP16 CPU warning
warnings.filterwarnings("ignore", message="FP16 is not supported on CPU")

# Load Whisper model once (base model is faster, small is smaller but less accurate)
model = whisper.load_model("base", device="cpu")



def speak(text):
    ttsx.say(text)
    ttsx.runAndWait()

def processCommand(c):
    if "open google" in c.lower():
        wb.open("https://google.com")
    elif "open youtube" in c.lower():
        wb.open("https://youtube.com")
    elif "open insta" in c.lower():
        wb.open("https://instagram.com")

def recognize_with_whisper(audio_data):
    with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmpfile:
        tmpfile.write(audio_data.get_wav_data())
        temp_path = tmpfile.name

    result = model.transcribe(temp_path)
    return result["text"]

if __name__ == "__main__":
    speak("Initializing Jarvis.......")
    while True:
        try:
            with sr.Microphone() as source:
                print("Listening for wake word...")
                audio = recognizer.listen(source, timeout=3, phrase_time_limit=1)
            word = recognize_with_whisper(audio)

            if word.lower().strip() == "jarvis":
                speak('Yup')
                with sr.Microphone() as source:
                    print("Jarvis Active.....")
                    audio = recognizer.listen(source)
                    command = recognize_with_whisper(audio)
                    processCommand(command)

        except Exception as e:
            print(f"Error: {e}")
