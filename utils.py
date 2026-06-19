import datetime

# 🕒 Current Time
def get_current_time():
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


# 📝 Log Messages (for debugging / history)
def log_message(message):
    time = get_current_time()
    print(f"[{time}] {message}")


# 🚨 Alert Level System
def get_alert_level(voice, emotion):
    if ("help" in voice or "emergency" in voice) and emotion == "fear":
        return "HIGH ALERT 🚨"
    elif "help" in voice:
        return "MEDIUM ALERT ⚠️"
    else:
        return "SAFE ✅"


# 🔍 Check Danger Keywords
def check_keywords(text):
    danger_words = ["help", "emergency", "save me", "danger"]
    for word in danger_words:
        if word in text:
            return True
    return False