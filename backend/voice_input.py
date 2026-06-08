import speech_recognition as sr

# ==========================
# LISTEN FUNCTION
# ==========================

def listen():

    recognizer = sr.Recognizer()

    with sr.Microphone() as source:

        print("Listening...")

        # REDUCE NOISE
        recognizer.adjust_for_ambient_noise(
            source,
            duration=1
        )

        # LISTEN
        audio = recognizer.listen(
            source,
            timeout=5,
            phrase_time_limit=5
        )

    try:

        print("Recognizing...")

        text = recognizer.recognize_google(
            audio
        )

        print("You said:", text)

        return text.lower()

    except sr.UnknownValueError:

        return ""

    except sr.RequestError:

        return "Speech service unavailable"