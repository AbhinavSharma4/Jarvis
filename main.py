import speech_recognition as sr # It enables computer to process and understand human speech 
import webbrowser as wb
import pyttsx3 as py #text to speech 
import time
import songLibrary as sl
import os

recognizer = sr.Recognizer()  # Recognizer help to take speech recognize functionality . # In this we initialize the pyttsx3

def speak(text):
    ttsx = py.init()
    ttsx.say(text)
    ttsx.runAndWait()
    ttsx.stop() 

def processCommand(c):
    if "open google" in c.lower():
        wb.open("https://google.com")
    elif "open youtube" in c.lower():
        wb.open("https://youtube.com")
    elif "open insta" in c.lower():
        wb.open("https://instagram.com")
    elif "open linkedin" in c.lower():
        wb.open("https://linkedin.com")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = sl.songs[song]
        wb.open(link)
    else:
        if "open notepad" in c.lower():
            os.system("notepad")
        elif "open ppt" in c.lower():
            os.system("start powerpnt")
        elif "open word" in c.lower():
            os.system("start winword")
        elif "open cmd" in c.lower():
            os.system("start cmd")

if __name__ == "__main__":
    speak("Initializing Jarvis.......")
    while True:
        #Listen for wake word "Jarvis"
        #obtain audio from microphone
        r = sr.Recognizer()
        print("Recognizing")
        try:
            with sr.Microphone() as source:
                print("Listening....")
                audio = r.listen(source, timeout=2, phrase_time_limit=1)
            word = r.recognize_google(audio)
            if "jarvis" in word.lower():
                speak("Yup")
                time.sleep(1)

                 
                # Listen for command
                with sr.Microphone() as source:
                    print("Jarvis Active.....")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)

                    processCommand(command)
        except Exception as e :
            print("Error: {0}".format(e))