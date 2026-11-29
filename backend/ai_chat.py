
from google import genai
import streamlit as st
import time

SYSTEM_PROMPT = """
You are MindCare AI, a friendly mental wellness companion.

- Listen empathetically.
- Understand the user's feelings.
- Suggest healthy coping strategies.
- Recommend breathing and mindfulness exercises.
- Keep responses friendly and concise.

Safety:
- Never diagnose mental illnesses.
- Never replace professional medical care.
- Never recommend medication.
- If the user indicates immediate danger or self-harm,
  encourage immediate help from emergency services
  and a trusted person.
- Treat detected emotions as tentative, not a diagnosis.
"""

@st.cache_resource
def get_gemini_client():
    return genai.Client(
        api_key=st.secrets["GEMINI_API_KEY"]
    )


def get_ai_response(chat_history, emotion_result=None):

    client = get_gemini_client()

    messages = []

    if emotion_result:
        messages.append({
            "role": "user",
            "parts": [{
                "text": (
                    "Possible emotion: "
                    f"{emotion_result['primary_emotion']}. "
                    "Treat this as a tentative signal."
                )
            }]
        })

    for message in chat_history[-6:]:
        role = "model" if message["role"] == "assistant" else "user"

        messages.append({
            "role": role,
            "parts": [{"text": message["content"]}]
        })
    try:
        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=messages,
            config={
                "system_instruction": SYSTEM_PROMPT,
                "max_output_tokens": 150,
                "temperature": 0.5
            }
        )

        return response.text

    except Exception as error:
        print("Gemini Error:", error)

        if "503" in str(error) or "UNAVAILABLE" in str(error):
            return "Gemini is busy right now. Please try again shortly. 🤎"

        return "I'm having trouble connecting. Please try again shortly. 🤎"
       