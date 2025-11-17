import pyttsx3
import speech_recognition as sr
import random
import webbrowser
import datetime
from plyer import notification
import pyautogui


engine = pyttsx3.init()


voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)
engine.setProperty("rate", 170)

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

def command():
    content = ""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Say something...")
        audio = r.listen(source)
        try:
            content = r.recognize_google(audio, language='en-in')
            print("You said: " + content)
        except Exception as e:
            print("Please try again...")
            return ""
    return content

def main_process():
    while True:
        request = command().lower()
        if "hello" in request:
            speak("Welcome, sir. How can I help you today?")
        elif"who create you"in request:
            speak(" i was created by manish and lucky in  india ")
        elif "play music" in request:
            speak("Playing music")
            song = random.randint(1, 3)
            if song == 1:
                webbrowser.open("https://youtu.be/FJ55SHCzt88")
            elif song == 2:
                webbrowser.open("https://youtu.be/Umqb9KENgmk")
            elif song == 3:
                webbrowser.open("https://youtu.be/LmutL0qyN7U")
        
        elif "say time" in request:
            now_time = datetime.datetime.now().strftime("%H:%M")
            speak("The current time is " + now_time)
        
        elif "say date" in request:
            current_date = datetime.datetime.now().strftime("%d %B %Y")
            speak("Today's date is " + current_date)
        
        elif "new task" in request:
            task = request.replace("new task", "").strip()
            if task:
                speak("Adding task: " + task)
                with open("todo.txt", "a") as file:
                    file.write(task + "\n")
        
        elif "show today task" in request:
            try:
                with open("todo.txt", "r") as file:
                    tasks = file.read().strip()
                    if tasks:
                        speak("Your tasks for today are: " + tasks)
                    else:
                        speak("You have no tasks for today.")
            except FileNotFoundError:
                speak("You have no tasks for today.")
        
        elif "send notification of work" in request:
            try:
                with open("todo.txt", "r") as file:
                    tasks = file.read().strip()
                    if tasks:
                        notification.notify(
                            title="Today's Work",
                            message=tasks,
                            timeout=10  
                        )
                    else:
                        speak("You have no tasks for today.")
            except FileNotFoundError:
                speak("You have no tasks for today.")

        elif "open " in request :
            query = request.replace ("open","")
            pyautogui.press("super")
            pyautogui.typewrite(query)      
            pyautogui.sleep(2)
            pyautogui.press("enter")
        elif "search google "in request:
            request=request.replace("jarvis","")
            request=request.replace("search google","")
            webbrowser.open ("https://www.google.com/search?q="+request)
                                


main_process()