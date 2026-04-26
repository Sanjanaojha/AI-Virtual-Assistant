import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import wikipedia

engine = pyttsx3.init()

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

def take_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)

    try:
        command = r.recognize_google(audio).lower()
        print("You:", command)
        return command
    except:
        return ""

def run_assistant():
    speak("Hello, I am your assistant")

    while True:
        command = take_command()

        if "time" in command:
            time = datetime.datetime.now().strftime("%H:%M")
            speak(f"Time is {time}")

        elif "date" in command:
            date = datetime.datetime.now().strftime("%d %B %Y")
            speak(f"Today is {date}")

        elif "open youtube" in command:
            webbrowser.open("https://youtube.com")

        elif "open google" in command:
            webbrowser.open("https://google.com")

        elif "wikipedia" in command:
            speak("What should I search?")
            query = take_command()
            try:
                result = wikipedia.summary(query, sentences=2)
                speak(result)
            except:
                speak("No result found")

        elif "stop" in command or "exit" in command:
            speak("Goodbye")
            break

        elif command != "":
            speak("I did not understand")

if __name__ == "__main__":
    run_assistant()