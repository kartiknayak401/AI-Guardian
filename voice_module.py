import speech_recognition as sr

def listen_voice():
    r = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            print("🎤 Listening...")
            r.adjust_for_ambient_noise(source)
            audio = r.listen(source, timeout=5)

        text = r.recognize_google(audio)
        print("You said:", text)
        return text.lower()

    except sr.WaitTimeoutError:
        print("⏱️ Listening timeout...")
        return ""

    except sr.UnknownValueError:
        print("❌ Could not understand audio")
        return ""

    except sr.RequestError:
        print("🌐 Network error")
        return ""

    except Exception as e:
        print("⚠️ Error:", e)
        print("👉 Switching to manual input")
        return input("Type command: ").lower()