import speech_recognition as sr
import pyttsx3

engine = pyttsx3.init()
engine.setProperty("rate", 165)
engine.setProperty("volume", 1.0)

# Female voice
voices = engine.getProperty("voices")
for v in voices:
    if "zira" in v.name.lower() or "female" in v.name.lower():
        engine.setProperty("voice", v.id)
        break

speaking = False


def speak(text):
    global speaking
    speaking = True
    engine.say(text)
    engine.runAndWait()
    speaking = False


def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source, duration=0.5)
        audio = r.listen(source)

    try:
        return r.recognize_google(audio).lower()
    except:
        return ""


WAKE_WORD = "hey assistant"

def listen_for_wake_word():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source, duration=0.5)

        while True:
            audio = r.listen(source)
            try:
                if WAKE_WORD in r.recognize_google(audio).lower():
                    speak("Yes?")
                    return
            except:
                pass
