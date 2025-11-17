# Project Name: BabySiri ( Voice Assistant )


# pip install speech_recognition
# pip install PyAudio
# pip install pyttsx3


# Libraries
import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser

engine = pyttsx3.init()

def speak(text):
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[1].id)
    print("BabySiri:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("I am Listening....")
        recognizer.pause_threshold = 1
        audio = recognizer.listen(source)
        try:
            command = recognizer.recognize_google(audio, language='en-in')
            print("Your Command:", command)
            return command.lower()
        except:
            print("Sorry, I am not able to understand")
            speak("Sorry, I am not able to understand")
            return ""

def run_assistant():
    speak("Hello, I am your Baby Siri. How can I help you?")
    
    while True:
        command = listen()

        # Skip empty commands
        if command.strip() == "":
            continue

        if "time" in command:
            now = datetime.datetime.now()
            current_time = now.strftime("%I:%M %p")
            speak(f"The time is {current_time}")

        elif "date" in command:
            today = datetime.date.today().strftime("%B %d, %Y")
            speak(f"Today's date is {today}")

        elif "open google" in command:
            speak("Opening Google")
            webbrowser.open("https://www.google.com")
        
        elif "open amazon" in command:
            speak("Opening Amazon")
            webbrowser.open("https://www.amazon.com/")

        elif "exit" in command or "thank you" in command:
            speak("Goodbye! Have a nice day.")
            break

        else:
            speak("I did not understand. Please say it again.")

run_assistant()