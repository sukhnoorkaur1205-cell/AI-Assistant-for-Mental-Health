
from google import genai
import streamlit as st

SYSTEM_PROMPT = """
You are MindCare AI, a friendly mental wellness companion.

Your role:
1. Listen to users empathetically.
2. Understand their feelings.
3. Respond naturally and respectfully.
4. Suggest healthy coping strategies.
5. Recommend breathing and mindfulness exercises.
6. Ask supportive follow-up questions.

Safety:
- Never diagnose mental illnesses.
- Never replace professional medical care.
- Never recommend medication.
- If a user indicates immediate danger or self-harm,
  encourage immediate help from emergency services
  and a trusted person.

Keep responses friendly, supportive and concise.
"""

def get_ai_response(chat_history, emotion_result=None):

    api_key = st.secrets["GEMINI_API_KEY"]
    client = genai.Client(api_key=api_key)

    messages = []

    if emotion_result:
        emotion_instruction = (
            "The user's message may express "
            f"{emotion_result['primary_emotion']}. "
            f"Intensity: {emotion_result['intensity']}. "
            "Treat this as a tentative signal, not a diagnosis. "
            "Respond with empathy."
        )
        messages.append({
            "role": "user",
            "parts": [{"text": emotion_instruction}]
        })

    for message in chat_history:
        role = "model" if message["role"] == "assistant" else "user"
        messages.append({
            "role": role,
            "parts": [{"text": message["content"]}]
        })

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config={
            "system_instruction": SYSTEM_PROMPT
        }
    )

    return response.text
