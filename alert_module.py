import pyttsx3

engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def trigger_alert():
    print("🚨 ALERT! USER IN DANGER")
    speak("Alert! User is in danger")