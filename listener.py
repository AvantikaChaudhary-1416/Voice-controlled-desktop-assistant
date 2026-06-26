import speech_recognition as sr

r = sr.Recognizer()

with sr.Microphone() as source:
    print("Calibrating microphone...")
    r.adjust_for_ambient_noise(source, duration=2)

def listen():
    with sr.Microphone() as source:
        print("Listening...")
        audio = r.listen(source)

    try:
        voice = r.recognize_google(audio, language="en-IN").lower()
        print(voice)
        return voice
    
    except sr.UnknownValueError:
        print("Didn't catch that.")
        return None
    
    except sr.RequestError:
        print("Internet connection error.")
        return None