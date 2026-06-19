from voice_module import listen_voice
from alert_module import trigger_alert, speak
from emotion_module import detect_emotion
from camera_module import start_camera

def main():
    print("🔐 ChahatAI Guardian Started...")

    while True:
        print("🎤 Waiting for voice command...")
        voice = listen_voice()

        print("Detected Voice:", voice)

        if "help" in voice or "emergency" in voice:
            speak("Checking situation")

            face = start_camera()   
            emotion = detect_emotion(face)

            print("Emotion:", emotion)

            if emotion == "fear":
                trigger_alert()
            else:
                print("User is safe")

        if "exit" in voice:
            print("Exiting program...")
            break


# ⚠️ MOST IMPORTANT LINE
if __name__ == "__main__":
    main()