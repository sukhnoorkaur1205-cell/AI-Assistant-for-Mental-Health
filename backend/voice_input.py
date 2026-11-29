
from faster_whisper import WhisperModel
import tempfile
import os

# Load speech recognition model
model = WhisperModel(
    "base",
    device="cpu",
    compute_type="int8"
)

def convert_voice_to_text(audio_bytes):

    # Save recorded audio temporarily
    with tempfile.NamedTemporaryFile(
        suffix=".wav",
        delete=False
    ) as temp_audio:

        temp_audio.write(audio_bytes)
        audio_path = temp_audio.name

    try:
        # Convert speech into text
        segments, info = model.transcribe(
            audio_path,
            beam_size=5
        )

        text = " ".join(
            segment.text for segment in segments
        )

        return text.strip()

    finally:
        if os.path.exists(audio_path):
            os.remove(audio_path)
