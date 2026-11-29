

import pyttsx3
import tempfile
import os

def generate_speech(text):

    engine = pyttsx3.init()

    engine.setProperty("rate", 165)
    engine.setProperty("volume", 1.0)

    audio_path = tempfile.mktemp(suffix=".wav")

    try:
        engine.save_to_file(text, audio_path)
        engine.runAndWait()
        engine.stop()

        with open(audio_path, "rb") as audio_file:
            audio_bytes = audio_file.read()

        return audio_bytes

    finally:
        if os.path.exists(audio_path):
            os.remove(audio_path)

