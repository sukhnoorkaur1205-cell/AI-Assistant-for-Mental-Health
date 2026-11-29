
from google import genai
import streamlit as st

SYSTEM_PROMPT = """
You are MindCare AI, a friendly mental wellness companion.

- Listen empathetically.
- Understand the user's feelings.
- Suggest simple, healthy coping strategies.
- Recommend breathing and mindfulness exercises.
- Ask supportive follow-up questions.
- Keep responses warm, concise and natural.

Safety:
- Never diagnose mental illnesses.
- Never replace professional medical care.
- Never recommend medication.
- If the user indicates immediate danger or self-harm,
  encourage immediate help from emergency services
  and a trusted person.
- Treat emotion detection as tentative, not a diagnosis.
"""

@st.cache_resource
def get_gemini_client():
    return genai.Client(
        api_key=st.secrets["GEMINI_API_KEY"]
    )


def get_ai_response(chat_history, emotion_result=None):

    client = get_gemini_client()

    messages = []

    # Keep only the latest 8 messages to reduce processing
    recent_history = chat_history[-8:]

    if emotion_result:
        emotion_instruction = (
            "Possible emotion: "
            f"{emotion_result['primary_emotion']}. "
            f"Intensity: {emotion_result['intensity']}. "
            "This is only a tentative signal."
        )

        messages.append({
            "role": "user",
            "parts": [{"text": emotion_instruction}]
        })

    for message in recent_history:
        role = "model" if message["role"] == "assistant" else "user"

        messages.append({
            "role": role,
            "parts": [{"text": message["content"]}]
        })

    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=messages,
        config={
            "system_instruction": SYSTEM_PROMPT,
            "max_output_tokens": 250,
            "temperature": 0.7
        }
    )

    return response.text


    
