
import ollama
import json

MODEL_NAME = "llama3.2:3b"


def detect_emotion(user_message):

    prompt = f"""
    Analyse the emotional signals in this user message.

    User message: {user_message}

    Identify:
    - primary_emotion
    - secondary_emotion
    - intensity
    - confidence

    Allowed primary emotions:
    happiness, sadness, anxiety, anger,
    loneliness, stress, calm, neutral, uncertain

    Allowed intensity:
    low, moderate, high, uncertain

    Rules:
    - Do not diagnose any mental illness.
    - Do not assume an emotion without evidence.
    - Use uncertain if the message is unclear.
    - Confidence must be a number from 0 to 1.
    - Return only valid JSON.

    Required JSON format:
    {{
        "primary_emotion": "sadness",
        "secondary_emotion": "loneliness",
        "intensity": "moderate",
        "confidence": 0.85
    }}
    """

    try:
        response = ollama.chat(
            model=MODEL_NAME,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            format="json"
        )

        result = json.loads(
            response["message"]["content"]
        )

        allowed_emotions = {
            "happiness", "sadness", "anxiety",
            "anger", "loneliness", "stress",
            "calm", "neutral", "uncertain"
        }

        allowed_intensities = {
            "low", "moderate", "high", "uncertain"
        }

        emotion = str(
            result.get("primary_emotion", "uncertain")
        ).lower()

        secondary = str(
            result.get("secondary_emotion", "none")
        ).lower()

        intensity = str(
            result.get("intensity", "uncertain")
        ).lower()

        confidence = float(
            result.get("confidence", 0)
        )

        if emotion not in allowed_emotions:
            emotion = "uncertain"

        if intensity not in allowed_intensities:
            intensity = "uncertain"

        if secondary not in allowed_emotions and secondary != "none":
            secondary = "none"

        confidence = max(0.0, min(1.0, confidence))

        return {
            "primary_emotion": emotion,
            "secondary_emotion": secondary,
            "intensity": intensity,
            "confidence": confidence
        }

    except Exception as e:
        print("Emotion detection error:", e)

        return {
            "primary_emotion": "uncertain",
            "secondary_emotion": "none",
            "intensity": "uncertain",
            "confidence": 0.0
        }
