import speech_recognition as sr #Translate our spoken words into texts
import pyttsx3 #text-to-speech converter
import datetime
import webbrowser #This lets the computer open websites in your internet browser
import wikipedia #This lets the computer search Wikipedia for information
import os, random, re, math

# We are getting the robot voice ready to speak.
def speak(text): # This block of code acts like the computer's mouth.
    engine = pyttsx3.init('sapi5') #'sapi5' is the standard voice tool for windows
    voices = engine.getProperty('voice') #Grab the voice which is in the computer
    engine.setProperty('voice', voices[0]) #Choose the voice (Usually male)
    engine.say(text)
    engine.runAndWait() # This tells the computer: "Wait until you finish speaking before doing anything else."

def wish_me():
    hour = datetime.datetime.now().hour 
    if hour>=0 and hour<12:
        speak("Good morning,sir")
    elif hour>=12 and hour<18:
        speak("Good afternoon,sir")
    else:
        speak("Good Evening,sir")

    speak("I am Jarvis, How can I help you today?")

def listen_command():
    #This block works like the computer's ears.
    r = sr.Recognizer() #A tool that recognize speech
    with sr.Microphone() as source:
        print("Listening....")
        r.pause_threshold = 1 #It waits 1 full second after you stop talking before it assumes you are done
        r.adjust_for_ambient_noise(source) #Clear the background noise
        audio = r.listen(source) #Records your voice

    try:
        print("Thinking..")
        #It send the recorded voice to Google to translate the sound into written words
        query = r.recognize_google(audio, language='en-in') 
        print(f"You said {query}\n")

    except Exception as e:
        print("I could not understand, what you say. Please say that again..")
        return "None"
    return query.lower()

# Open Applications
APPS = {
    "notepad"        : "notepad.exe",
    "calculator"     : "calc.exe",
    "paint"          : "mspaint.exe",
    "task manager"   : "taskmgr.exe",
    "file explorer"  : "explorer.exe",
    "command prompt" : "cmd.exe",
    "word"           : r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE",
    "excel"          : r"C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE",
    "powerpoint"     : r"C:\Program Files\Microsoft Office\root\Office16\POWERPNT.EXE",
    "chrome"         : r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "vs code"        : r"C:\Users\personal\AppData\Local\Programs\Microsoft VS Code\Code.exe"
}
def get_application(query):
    for app_name, app_path in APPS.items():
        if app_name in query:
            speak(f"Opening {app_name}, sir.")
            try:
                os.startfile(app_path)
            except Exception:
                os.system(f'start {app_name}') 
            return True
    speak("Sorry sir, I don't know that application.")
    return False
#TELL JOKES
JOKES = [
    "Why don't scientists trust atoms? Because they make up everything!",
    "I told my computer I needed a break. Now it won't stop sending me Kit-Kat ads.",
    "Why did the programmer quit his job? Because he didn't get arrays.",
    "I would tell you a joke about UDP... but you might not get it.",
    "Why do Java developers wear glasses? Because they don't C#.",
    "A SQL query walks into a bar, walks up to two tables and asks: Can I join you?",
    "Why was the computer cold? It left its Windows open.",
    "How many programmers does it take to change a light bulb? None — that's a hardware problem.",
    "Why did the computer go to the doctor? Because it had a virus!",
    "I tried to come up with a joke about infinity... but I couldn't find the end.",
    "Why do programmers prefer dark mode? Because light attracts bugs!",
    "What do you call a fish without eyes? A fsh.",
    "Why can't Elsa have a balloon? Because she'll let it go.",
    "I asked Jarvis to tell me a joke... and here we are.",
    "Why did the scarecrow win an award? Because he was outstanding in his field.",
]
def tell_jokes():
    jokes = random.choice(JOKES)
    speak(jokes)

#Calculator
def calculator(query):
    try:
        # Extracts all numbers from the spoken sentence and converts them to floats.
        numbers = list(map(float, re.findall(r'\d+\.?\d*', query)))
        result = None
        
        # Make sure we actually found numbers before trying to calculate
        if not numbers:
            speak("Sorry sir, I didn't catch any numbers to calculate.")
            return

        if "plus" in query or "add" in query or "sum" in query or "+" in query:
            result = numbers[0] + numbers[1]
        elif "minus" in query or "subtract" in query or "-" in query:
            result = numbers[0] - numbers[1]
        elif "multiply" in query or "times" in query or "*" in query or "x" in query:
            result = numbers[0] * numbers[1]
        elif "divide" in query or "/" in query:
            if numbers[1] == 0:               
                speak("Sir, you cannot divide by zero.")
                return
            result = numbers[0] / numbers[1]
        elif "square" in query and "root" not in query: 
            result = numbers[0] ** 2
        elif "power" in query or "^" in query:
            result = numbers[0] ** numbers[1]
        elif "square root" in query or "root" in query:
            result = math.sqrt(numbers[0])
        elif "percentage" in query or "percent" in query or "%" in query:
            if "of" in query:
                result = (numbers[0] / 100) * numbers[1]
            else:
                result = numbers[0] / 100
        else:
            speak("Sorry sir, I can not perform that.")
            return

        result = round(result, 2)
        speak(f"The Result is: {result}")
        print(f"Answer: {result}")
        
    except IndexError:
        speak("Sorry sir, I need two numbers to do that math.")
    except Exception as e:
        speak("Sorry sir, I could not perform the calculation.")
        print(f"Error: {e}")

if __name__ == "__main__":
    wish_me() #Say Hello first
    try:
        while True:
            query = listen_command()

            if query == "None":
                continue

            if "search" in query:
                speak("Searching Wikipedia")
                query = query.replace("search","")
                results = wikipedia.summary(query,sentences=2)
                speak("According to Wikipedia")
                print(results)
                speak(results)

            elif "open youtube" in query:
                speak("Opening Youtube,sir")
                webbrowser.open("youtube.com")
            
            elif "open google" in query:
                speak("Opening Google,sir")
                webbrowser.open("google.com")

            elif "what time is it" in query or "the time" in query:
                time = datetime.datetime.now().strftime("%I:%M %p")
                speak(f"Sir, the time is {time}")

            elif "open" in query:
                get_application(query)

            elif "tell me a joke" in query or "make me laugh" in query or "tell me something funny" in query:
                tell_jokes()
            
            elif any(w in query for w in ("calculate","evaluate")):
                print("DEBUG — going to calculator")      
                calculator(query)
        
            elif 'stop listening' in query or 'sleep' in query or 'exit' in query:
                speak("Goodbye sir, shutting down.")
                break
    except KeyboardInterrupt:
        speak("Goodbye sir, shutting down.")
