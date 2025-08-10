import pyttsx3
import speech_recognition as sr
import datetime
import time
import os
import webbrowser
import wikipedia
import pywhatkit
import pyjokes

engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice',voices[0].id)

def speak(text):    
    engine.say(text)
    engine.runAndWait()
    
def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listing.....")
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)
    try:
        print("Recogniting.....")
        text = r.recognize_google(audio, language='en-in')
        text = text.lower()
        print(text)
        return text
            
    except Exception as e:
        print("Can't able to hear your voice")
        
def wish():
    hour = int(datetime.datetime.now().hour)
    tt = time.strftime("%I:%M %p")
    
    if hour >= 0 and hour <= 12:
        print("Good Morning Sir"+" it is "+tt)
        speak("Good Morning Sir"+" it is "+tt) 
    
    elif hour >= 12 and hour <= 18:
        print("Good Afternoon Sir"+" it is "+tt)
        speak("Good Afternoon Sir"+" it is "+tt)
    
    else:
        print("Good Evening Sir"+" it is "+tt)
        speak("Good Evening Sir"+" it is "+tt)
        
    speak("I AM VICKY, HOW MAY I HELP YOU Sir...")
    
def open_notpad():
    print("opening notepad....")
    speak("opening notepad....")
    path = "C:\\WINDOWS\\system32\\notepad.exe"
    os.startfile(path)
    
def close_notepad():
    print("closing notepad....")
    speak("closing notepad....")
    os.system("taskkill /f /im notepad.exe")
    
def open_chrome():
    speak("opening chorme....")
    path = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"
    os.startfile(path)
    
def close_chrome():
    speak("closing chrome....")
    os.system("taskkill /f /im chrome.exe")
    
def youtube():
    speak("opening youtube....")
    webbrowser.open("www.youtube.com")

def google():
    speak("what should i search in google sir...")            
    qn = listen().lower()
    webbrowser.open(f"https://www.google.com/search?q={qn}")
    
def wiki():
    speak("what should i search in wikipedia sir...")
    qn = listen().lower()
    result = wikipedia.summary(qn, sentences=2)
    print(result)
    speak(result)
    
def play_yt():
    speak("what should i search in youtube sir...")
    name = listen()
    speak("playing "+ name)
    pywhatkit.playonyt(name)
    
def jokes():
    speak("just wait thinking jokes...")
    joke = pyjokes.get_joke()
    print(joke)
    speak(joke)
        
if __name__ == "__main__":
    wish()
    while True:
        text = listen().lower()
        if "open notepad" in text:
            open_notpad()
        elif "close notepad" in text:
            close_notepad()
        elif "open chrome" in text:
            open_chrome()
        elif "close chrome" in text:
            close_chrome()
        elif "open youtube" in text:
            youtube()
        elif "open google" in text:
            google()
        elif "wikipedia" in text:
            wiki()
        elif "play youtube" in text:
            play_yt()
        elif "tell joke" in text:
            jokes()
        elif "who are you" in text:
            print("i am vicky your personal artifical intelligence")
            speak("i am vicky your personal artifical intelligence")
        elif "stop" in text:
            speak("stopping the program...")
            speak("bye bye bye")
            break    