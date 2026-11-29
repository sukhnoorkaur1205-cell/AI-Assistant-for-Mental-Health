


from gtts import gTTS
import tempfile
import os

def generate_speech(text):

    audio_path = None

    try:
        with tempfile.NamedTemporaryFile(
            suffix=".mp3", delete=False
        ) as audio_file:
            audio_path = audio_file.name

        tts = gTTS(text=text, lang="en")
        tts.save(audio_path)

        with open(audio_path, "rb") as file:
            audio_bytes = file.read()

        return audio_bytes

    except Exception as e:
        print("Speech generation error:", e)
        return None

    finally:
        if audio_path and os.path.exists(audio_path):
            os.remove(audio_path)
