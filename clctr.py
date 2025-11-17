import speech_recognition as sr
import pyttsx3

# Initialize the recognizer and text-to-speech engine
recognizer = sr.Recognizer()
engine = pyttsx3.init()

# Function to speak output
def speak(text):
    engine.say(text)
    engine.runAndWait()

# Function to listen to the user's command
def listen():
    with sr.Microphone() as source:
        print("Listening for your command...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        print("Recognizing...")
        query = recognizer.recognize_google(audio)
        print(f"User said: {query}")
        return query.lower()
    except sr.UnknownValueError:
        print("Sorry, I could not understand the audio.")
        return None
    except sr.RequestError:
        print("Could not request results from Google Speech Recognition service.")
        return None

# Function to evaluate the arithmetic expression
def calculate(expression):
    try:
        result = eval(expression)
        return result
    except Exception as e:
        return "Error in calculation: " + str(e)

# Main function to control the flow
def voice_calculator():
    speak("Welcome to Voice Calculator. Please tell me your calculation.")
    
    while True:
        # Listen for the user input
        query = listen()
        if query:
            if "exit" in query or "quit" in query:
                speak("Goodbye!")
                break
            
            if "calculate" in query or "compute" in query:
                speak("Please say the expression.")
                expression = listen()
                if expression:
                    result = calculate(expression)
                    speak(f"The result is {result}.")
            else:
                speak("Please say 'calculate' followed by your expression.")

if __name__ == "__main__":
    voice_calculator()
