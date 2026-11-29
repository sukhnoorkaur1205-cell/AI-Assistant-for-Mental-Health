
import streamlit as st
import pandas as pd
import datetime
import plotly.express as px
import streamlit.components.v1 as components

from streamlit_mic_recorder import mic_recorder

from backend.voice_input import convert_voice_to_text
from backend.voice_output import generate_speech

from backend.auth import (
    register_user,
    authenticate_user,
    get_user_profile,
    save_user_profile
)

from backend.ml_assessment import assess_mental_wellness
from backend.ai_chat import get_ai_response



# -----------------------------------------
# AI SELF-CARE RECOMMENDATION ENGINE
# -----------------------------------------

def get_self_care_recommendations(mood, stress, anxiety, depression):

    recommendations = []

    if mood == "Stressed" or stress >= 7:
        recommendations.extend([
            "🌬️ Try your guided breathing exercise for 2 minutes.",
            "🌿 Take a 10-minute break away from screens.",
            "📝 Write down what is making you feel stressed."
        ])

    if mood == "Anxious" or anxiety >= 7:
        recommendations.extend([
            "🧘 Try the 5-4-3-2-1 grounding technique.",
            "🤎 Sit somewhere comfortable and breathe slowly.",
            "📔 Write down your thoughts in your daily journal."
        ])

    if mood == "Sad" or depression >= 7:
        recommendations.extend([
            "💗 Read a positive affirmation.",
            "🌸 Do one small activity that you enjoy.",
            "📝 Express your feelings in your journal."
        ])

    if mood == "Lonely":
        recommendations.extend([
            "📞 Talk to a trusted friend or family member.",
            "🌷 Spend time doing an activity you enjoy.",
            "🤎 Write down three things you appreciate."
        ])

    if mood == "Happy":
        recommendations.extend([
            "✨ Write down what made you happy today.",
            "💗 Continue your healthy daily habits.",
            "🌸 Save three things you are grateful for."
        ])

    if mood == "Calm":
        recommendations.extend([
            "🧘 Continue practising mindfulness.",
            "🌿 Enjoy a peaceful walk.",
            "📔 Record your positive thoughts."
        ])

    if stress >= 7 and not any(
        "breathing" in item for item in recommendations
    ):
        recommendations.append(
            "🌬️ Try a short guided breathing session."
        )

    if not recommendations:
        recommendations = [
            "🌸 Continue your daily self-care routine.",
            "💗 Take time to relax and understand your feelings.",
            "📔 Write a few positive thoughts in your journal."
        ]

    return list(dict.fromkeys(recommendations))


# -----------------------------------------
# PAGE CONFIGURATION
# -----------------------------------------

st.set_page_config(
    page_title="MindCare AI",
    page_icon="🧠",
    layout="wide"
)


# -----------------------------------------
# USER AUTHENTICATION
# -----------------------------------------

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user" not in st.session_state:
    st.session_state.user = None


def login_page():

    st.markdown(
        "<h1 style='text-align:center;color:#704B3A;'>MindCare AI</h1>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<p style='text-align:center;'>Your personal wellness space 🌿</p>",
        unsafe_allow_html=True
    )

    choice = st.radio(
        "Choose an option",
        ["Login", "Register"],
        horizontal=True
    )

    if choice == "Register":

        st.subheader("Create your account")

        name = st.text_input("Full name")
        email = st.text_input("Email address")

        password = st.text_input(
            "Create password",
            type="password"
        )

        confirm_password = st.text_input(
            "Confirm password",
            type="password"
        )

        if st.button("Create Account"):

            if password != confirm_password:
                st.error("Passwords do not match.")

            else:
                success, message = register_user(
                    name, email, password
                )

                if success:
                    st.success(message)
                    st.info(
                        "Please select Login to access your account."
                    )
                else:
                    st.error(message)

    else:

        st.subheader("Welcome back!")

        email = st.text_input(
            "Email",
            key="login_email"
        )

        password = st.text_input(
            "Password",
            type="password",
            key="login_password"
        )

        if st.button("Login"):

            user = authenticate_user(email, password)

            if user:
                st.session_state.logged_in = True
                st.session_state.user = user
                st.rerun()

            else:
                st.error("Invalid email or password.")


if not st.session_state.logged_in:
    login_page()
    st.stop()


# -----------------------------------------
# WEBSITE TITLE
# -----------------------------------------

st.title("🧠 AI Assistant for Mental Health")

st.subheader("Your Personal Mental Wellness Companion")

st.write(
    "Welcome! This platform helps you understand "
    "your emotions and take care of your mental wellness."
)


# -----------------------------------------
# SIDEBAR NAVIGATION
# -----------------------------------------

st.sidebar.markdown(
    "<h2 style='text-align:center;color:#704B3A;'>🤎 MindCare AI</h2>",
    unsafe_allow_html=True
)

st.sidebar.markdown("---")

menu = st.sidebar.radio(
    "NAVIGATION",
    [
        "🏠 Home",
        "🤎 AI Chat Companion",
        "🌸 Mood Tracker",
        "🧠 Mental Health Assessment",
        "🌿 Self Care",
        "📊 Analytics",
        "👤 My Profile"
    ]
)

menu = menu.split(" ", 1)[1]



# -----------------------------------------
# HOME PAGE - IMPROVED DASHBOARD
# -----------------------------------------

if menu == "Home":

    st.markdown("""
        <div style="
            background: linear-gradient(120deg, #E8C2A8, #F8E9DC);
            padding: 35px;
            border-radius: 22px;
            border: 1px solid #D9BDA8;
            margin-bottom: 25px;
        ">
            <h1 style="color:#704B3A;">
                Welcome to MindCare AI 🤎
            </h1>
            <h3 style="color:#704B3A;">
                Your mind deserves care, kindness and peace.
            </h3>
            <p style="color:#704B3A;">
                Take a moment for yourself. Explore your emotions,
                understand your wellness and build healthy habits.
            </p>
        </div>
    """, unsafe_allow_html=True)

    st.subheader("🌸 Your Wellness Dashboard")

    st.write("Explore the different features of MindCare AI.")

    # FEATURE CARDS

    features = [
        ("🤎 AI Chat Companion",
         "Share your thoughts and talk with your AI companion."),

        ("🌸 Mood Tracker",
         "Record your daily emotions and understand your moods."),

        ("🧠 Mental Health Assessment",
         "Check your stress, anxiety and low mood levels."),

        ("🌿 Self Care",
         "Explore breathing, meditation and positive affirmations."),

        ("📊 Analytics",
         "View your wellness history and progress."),

        ("👤 My Profile",
         "View your personal account information.")
    ]

    for i in range(0, len(features), 3):

        cols = st.columns(3)

        for j, col in enumerate(cols):

            index = i + j

            if index < len(features):

                title, description = features[index]

                with col:

                    st.markdown(f"""
                        <div style="
                            background:#FFFFFF;
                            padding:22px;
                            border-radius:18px;
                            border:1px solid #E8D8C8;
                            min-height:155px;
                            margin-bottom:15px;
                            box-shadow:0 3px 10px rgba(112,75,58,0.08);
                        ">
                            <h3 style="color:#704B3A;">
                                {title}
                            </h3>
                            <p style="color:#705B50;">
                                {description}
                            </p>
                        </div>
                    """, unsafe_allow_html=True)

    st.divider()

    # IMAGE SLIDER

    st.header("✨ A Little Inspiration For You")

    slides = [
        {
            "title": "Your Mental Wellness Matters 🌿",
            "description": "Your feelings deserve care and attention.",
            "image": "https://images.unsplash.com/photo-1506126613408-eca07ce68773?w=1200"
        },
        {
            "title": "Breathe. Relax. Begin Again 🌸",
            "description": "Slow down and give yourself some peace.",
            "image": "https://images.unsplash.com/photo-1508672019048-805c876b67e2?w=1200"
        },
        {
            "title": "Small Steps, Big Changes ✨",
            "description": "Every little step towards self-care is progress.",
            "image": "https://images.unsplash.com/photo-1470252649378-9c29740c9fa8?w=1200"
        }
    ]

    if "slide_index" not in st.session_state:
        st.session_state.slide_index = 0

    current_slide = slides[st.session_state.slide_index]

    st.image(
        current_slide["image"],
       width="stretch"
    )

    st.subheader(current_slide["title"])
    st.write(current_slide["description"])

    col1, col2 = st.columns(2)

    with col1:
        if st.button("⬅ Previous"):
            st.session_state.slide_index = (
                st.session_state.slide_index - 1
            ) % len(slides)
            st.rerun()

    with col2:
        if st.button("Next ➡"):
            st.session_state.slide_index = (
                st.session_state.slide_index + 1
            ) % len(slides)
            st.rerun()

    st.divider()

    # LEARNING SECTION

    st.header("🌿 Learn About Mental Wellness")

    learning_slides = [
        {
            "title": "1. Understanding Mental Wellness",
            "content": "Understand your emotions, take breaks and talk to someone you trust."
        },
        {
            "title": "2. Understanding Stress",
            "content": "Practice deep breathing, take breaks and divide large tasks into smaller steps."
        },
        {
            "title": "3. Understanding Anxiety",
            "content": "Try grounding exercises, mindful breathing and talking to someone supportive."
        },
        {
            "title": "4. Building Healthy Habits",
            "content": "Maintain a sleep routine, stay hydrated, walk regularly and write in your journal."
        }
    ]

    if "learning_index" not in st.session_state:
        st.session_state.learning_index = 0

    current_learning = learning_slides[
        st.session_state.learning_index
    ]

    st.markdown(f"""
        <div style="
            background:#E8D8C8;
            padding:25px;
            border-radius:18px;
            border:1px solid #D9BDA8;
        ">
            <h3 style="color:#704B3A;">
                {current_learning['title']}
            </h3>
            <p style="color:#513B30;">
                {current_learning['content']}
            </p>
        </div>
    """, unsafe_allow_html=True)

    previous, space, next_slide = st.columns([1, 2, 1])

    with previous:
        if st.button("⬅ Previous Topic"):
            st.session_state.learning_index = (
                st.session_state.learning_index - 1
            ) % len(learning_slides)
            st.rerun()

    with next_slide:
        if st.button("Next Topic ➡"):
            st.session_state.learning_index = (
                st.session_state.learning_index + 1
            ) % len(learning_slides)
            st.rerun()

    st.info(
        "MindCare AI supports mental wellness and is not "
        "a replacement for professional mental health care."
    )

# -----------------------------------------
# AI CHAT COMPANION
# -----------------------------------------

elif menu == "AI Chat Companion":

    st.header("🤎 MindCare AI Companion")

    st.write(
        "A safe space to talk, share and understand your feelings."
    )

    st.subheader("🌸 What would you like to talk about?")

    col1, col2 = st.columns(2)

    with col1:

        if st.button("😟 Stress & Pressure"):
            st.session_state.chat_topic = (
                "I am feeling stressed and pressured. Can you help me?"
            )

        if st.button("💗 Relationships"):
            st.session_state.chat_topic = (
                "I want to talk about my relationships and feelings."
            )

    with col2:

        if st.button("🌿 Anxiety"):
            st.session_state.chat_topic = (
                "I am feeling anxious. Please help me relax."
            )

        if st.button("✨ Motivation"):
            st.session_state.chat_topic = (
                "I need some motivation and positive encouragement."
            )

    if "chat_topic" in st.session_state:
        st.info(
            "Selected topic: " + st.session_state.chat_topic
        )

    if "ai_messages" not in st.session_state:
        st.session_state.ai_messages = []

    if st.button("Clear Conversation"):
        st.session_state.ai_messages = []
        st.rerun()

    # Display previous messages
    for message in st.session_state.ai_messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # -------------------------------------
    # VOICE INPUT
    # -------------------------------------

    audio = mic_recorder(
        start_prompt="🎙️ Start Speaking",
        stop_prompt="⏹️ Stop Recording",
        key="mindcare_mic"
    )

    if audio:

        st.audio(
            audio["bytes"],
            format="audio/wav"
        )

        with st.spinner("Converting your voice into text..."):

            try:

                voice_text = convert_voice_to_text(
                    audio["bytes"]
                )

                if voice_text:

                    st.success(
                        "Voice converted successfully!"
                    )

                    st.write("You said:", voice_text)

                    st.session_state.ai_messages.append({
                        "role": "user",
                        "content": voice_text
                    })

                    with st.chat_message("user"):
                        st.write(voice_text)

                    with st.chat_message("assistant"):

                        with st.spinner(
                            "MindCare AI is thinking..."
                        ):

                            # Generate AI response
                            response = get_ai_response(
                                st.session_state.ai_messages
                            )

                            st.markdown(response)

                            # Voice output
                            try:

                                speech_audio = generate_speech(
                                    response
                                )

                                st.audio(
                                    speech_audio,
                                    format="audio/wav"
                                )

                            except Exception as e:

                                st.warning(
                                    f"Voice output unavailable: {e}"
                                )

                            # Save assistant response
                            st.session_state.ai_messages.append({
                                "role": "assistant",
                                "content": response
                            })

                else:

                    st.warning(
                        "I couldn't understand the audio. Please try again."
                    )

            except Exception as e:

                st.error(
                    f"Voice recognition error: {e}"
                )

    # -------------------------------------
    # START CONVERSATION TOPIC
    # -------------------------------------

    if "chat_topic" in st.session_state:

        if st.button("💬 Start Conversation"):

            topic_message = st.session_state.chat_topic

            st.session_state.ai_messages.append({
                "role": "user",
                "content": topic_message
            })

            try:

                with st.spinner("MindCare AI is thinking..."):

                    response = get_ai_response(
                        st.session_state.ai_messages
                    )

                    st.session_state.ai_messages.append({
                        "role": "assistant",
                        "content": response
                    })

                del st.session_state.chat_topic

                st.rerun()

            except Exception as e:

                st.error(
                    f"AI connection failed: {e}"
                )

    # -------------------------------------
    # TEXT CHAT
    # -------------------------------------

    user_input = st.chat_input(
        "How are you feeling today?"
    )

    if user_input:

        st.session_state.ai_messages.append({
            "role": "user",
            "content": user_input
        })

        with st.chat_message("user"):
            st.write(user_input)

        with st.chat_message("assistant"):

            with st.spinner("MindCare AI is thinking..."):

                try:

                    response = get_ai_response(
                        st.session_state.ai_messages
                    )

                    st.markdown(response)

                    # Voice output
                    try:

                        speech_audio = generate_speech(
                            response
                        )

                        st.audio(
                            speech_audio,
                            format="audio/wav"
                        )

                    except Exception as e:

                        st.warning(
                            f"Voice output unavailable: {e}"
                        )

                    # Save assistant response
                    st.session_state.ai_messages.append({
                        "role": "assistant",
                        "content": response
                    })

                except Exception as e:

                    st.error(
                        f"AI connection failed: {e}"
                    )


# -----------------------------------------
# MOOD TRACKER
# -----------------------------------------

elif menu == "Mood Tracker":

    st.header("🌸 Daily Mood Tracker")

    st.write(
        "Take a moment to understand your emotions."
    )

    mood = st.selectbox(
        "How are you feeling today?",
        ["Happy", "Sad", "Anxious", "Stressed", "Calm", "Lonely"]
    )

    if st.button("Save My Mood"):

        st.session_state.selected_mood = mood

        if "mood_history" not in st.session_state:
            st.session_state.mood_history = []

        st.session_state.mood_history.append({
            "Date": datetime.date.today().strftime("%d-%m-%Y"),
            "Mood": mood
        })

        st.success(
            "Your mood has been recorded! 🤎"
        )

        responses = {
            "Happy": "That's wonderful! Keep enjoying your day.",
            "Sad": "It's okay to feel sad. Be kind to yourself.",
            "Anxious": "Try taking a few slow, gentle breaths.",
            "Stressed": "Take a short break and relax.",
            "Calm": "Enjoy this peaceful moment.",
            "Lonely": "Consider connecting with someone you trust."
        }

        st.info(responses[mood])

        suggestions = get_self_care_recommendations(
            mood, 5, 5, 5
        )

        st.subheader("🤖 Your Self-Care Suggestions")

        for suggestion in suggestions:
            st.write(suggestion)

    if (
        "mood_history" in st.session_state
        and st.session_state.mood_history
    ):

        st.subheader("📖 Your Previous Mood Records")

        mood_df = pd.DataFrame(
            st.session_state.mood_history
        )

        st.dataframe(
            mood_df,
            use_container_width=True,
            hide_index=True
        )

    st.divider()

    st.subheader("📔 My Daily Journal")

    journal_entry = st.text_area(
        "Write about your day and feelings:",
        placeholder="How was your day? What is on your mind?"
    )

    if st.button("Save Journal Entry"):

        if journal_entry.strip():

            if "journal_entries" not in st.session_state:
                st.session_state.journal_entries = []

            st.session_state.journal_entries.append({
                "date": datetime.date.today().strftime("%d-%m-%Y"),
                "entry": journal_entry
            })

            st.success(
                "Your journal entry has been saved! ❤️"
            )

        else:

            st.warning(
                "Please write something before saving."
            )


# -----------------------------------------
# MENTAL HEALTH ASSESSMENT
# -----------------------------------------

elif menu == "Mental Health Assessment":

    st.header("Mental Wellness Check")

    st.write(
        "Answer these questions about your recent feelings."
    )

    stress = st.slider(
        "How stressed have you been feeling?",
        0, 10, 5
    )

    anxiety = st.slider(
        "How anxious have you been feeling?",
        0, 10, 5
    )

    depression = st.slider(
        "How low or down have you been feeling?",
        0, 10, 5
    )

    if st.button("Submit Assessment"):

        results = assess_mental_wellness(
            stress,
            anxiety,
            depression
        )

        if "assessment_history" not in st.session_state:
            st.session_state.assessment_history = []

        st.session_state.assessment_history.append({
            "Date": datetime.date.today(),
            "Stress": stress,
            "Anxiety": anxiety,
            "Low Mood": depression
        })

        st.subheader("Your Wellness Results 🌿")

        for category, score in results.items():
            st.write(f"**{category}:** {score}/10")

        st.info(
            "These are self-reported wellness scores, "
            "not an ML prediction or medical diagnosis."
        )


# -----------------------------------------
# SELF CARE PAGE
# -----------------------------------------

elif menu == "Self Care":

    st.header("Take Care of Yourself 🌱")

    st.write(
        "Relax and explore activities to support your wellness."
    )

    st.divider()

    # Personalized recommendations
    st.subheader(
        "🤖 AI Personalized Self-Care Recommendations"
    )

    st.write(
        "Get self-care suggestions based on your mood "
        "and recent wellness assessment."
    )

    recommendation_mood = st.selectbox(
        "How are you feeling right now?",
        ["Happy", "Sad", "Anxious", "Stressed", "Calm", "Lonely"],
        key="recommendation_mood"
    )

    stress_score = st.slider(
        "Your stress level",
        0, 10, 5,
        key="recommendation_stress"
    )

    anxiety_score = st.slider(
        "Your anxiety level",
        0, 10, 5,
        key="recommendation_anxiety"
    )

    depression_score = st.slider(
        "Your low mood level",
        0, 10, 5,
        key="recommendation_depression"
    )

    if st.button("✨ Generate My Recommendations"):

        suggestions = get_self_care_recommendations(
            recommendation_mood,
            stress_score,
            anxiety_score,
            depression_score
        )

        st.session_state.self_care_suggestions = suggestions

    if "self_care_suggestions" in st.session_state:

        st.success(
            "Your personalized self-care suggestions are ready! 🤎"
        )

        for suggestion in st.session_state.self_care_suggestions:

            st.markdown(
                f"""
                <div style="
                    background-color:#E8D8C8;
                    padding:15px;
                    border-radius:12px;
                    margin-bottom:10px;
                    color:#704B3A;
                ">
                    {suggestion}
                </div>
                """,
                unsafe_allow_html=True
            )

    # -------------------------------------
    # GUIDED BREATHING
    # -------------------------------------

    st.divider()

    st.subheader("🌬️ Guided Breathing Exercise")

    components.html("""
    <div style="
        text-align:center;
        background:#F5E8DC;
        padding:25px;
        border-radius:20px;
        color:#704B3A;
    ">

        <h2 id="phase">Ready to Relax? 🤎</h2>

        <div id="circle" style="
            width:110px;
            height:110px;
            background:#D9A58B;
            border-radius:50%;
            margin:25px auto;
            transform:scale(0.75);
            transition:transform 4s ease;
        "></div>

        <h1 id="count">4</h1>
        <p id="instruction">Press Start</p>

        <button onclick="startBreathing()">▶ Start</button>
        <button onclick="pauseBreathing()">⏸ Pause</button>
        <button onclick="resetBreathing()">↻ Reset</button>

    </div>

    <script>
    let phases = [
        ["🌸 Breathe In", 4, "1.25"],
        ["Hold", 4, "1.25"],
        ["🌿 Breathe Out", 6, "0.75"]
    ];

    let index = 0;
    let count = 4;
    let timer = null;

    function update() {
        document.getElementById("phase").innerText =
            phases[index][0];

        document.getElementById("count").innerText = count;

        document.getElementById("instruction").innerText =
            "Follow the breathing circle";

        let circle = document.getElementById("circle");

        circle.style.transitionDuration =
            phases[index][1] + "s";

        circle.style.transform =
            "scale(" + phases[index][2] + ")";
    }

    function tick() {
        count--;

        if (count === 0) {
            index = (index + 1) % phases.length;
            count = phases[index][1];
        }

        update();
    }

    function startBreathing() {
        if (timer !== null) return;

        update();
        timer = setInterval(tick, 1000);
    }

    function pauseBreathing() {
        clearInterval(timer);
        timer = null;
    }

    function resetBreathing() {
        clearInterval(timer);
        timer = null;

        index = 0;
        count = 4;

        document.getElementById("phase").innerText =
            "Ready to Relax? 🤎";

        document.getElementById("count").innerText = "4";

        document.getElementById("instruction").innerText =
            "Press Start";

        let circle = document.getElementById("circle");

        circle.style.transitionDuration = "0.5s";
        circle.style.transform = "scale(0.75)";
    }
    </script>
    """, height=380)

    st.info(
        "Inhale 4 seconds • Hold 4 seconds • Exhale 6 seconds"
    )

    # -------------------------------------
    # POSITIVE AFFIRMATIONS
    # -------------------------------------

    st.divider()

    st.subheader("💗 Daily Positive Affirmations")

    affirmations = [
        "I am worthy of love, care and happiness.",
        "I am stronger than my challenges.",
        "I deserve peace and positivity.",
        "Every day is a new opportunity to grow.",
        "I am proud of how far I have come.",
        "My feelings are valid and important.",
        "I choose progress over perfection."
    ]

    if "affirmation_index" not in st.session_state:
        st.session_state.affirmation_index = 0

    st.markdown(
        f"""
        <div style="
            background-color:#E8D8C8;
            padding:25px;
            border-radius:18px;
            text-align:center;
            color:#704B3A;
        ">
            <h3>
                {affirmations[st.session_state.affirmation_index]}
            </h3>
            <p>✨ A little reminder for you today ✨</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    if st.button("💗 Show Another Affirmation"):

        st.session_state.affirmation_index = (
            st.session_state.affirmation_index + 1
        ) % len(affirmations)

        st.rerun()

    # -------------------------------------
    # GRATITUDE JOURNAL
    # -------------------------------------

    st.divider()

    st.subheader("🌸 My Gratitude Journal")

    st.write(
        "Write three little things that made you grateful today."
    )

    gratitude_1 = st.text_input(
        "1. I am grateful for..."
    )

    gratitude_2 = st.text_input(
        "2. I appreciate..."
    )

    gratitude_3 = st.text_input(
        "3. Something that made me smile..."
    )

    if st.button("💗 Save Gratitude"):

        if (
            gratitude_1.strip()
            and gratitude_2.strip()
            and gratitude_3.strip()
        ):

            if "gratitude_entries" not in st.session_state:
                st.session_state.gratitude_entries = []

            st.session_state.gratitude_entries.append({
                "Date": datetime.date.today().strftime("%d-%m-%Y"),
                "Grateful for": gratitude_1,
                "I appreciate": gratitude_2,
                "Made me smile": gratitude_3
            })

            st.success(
                "Your gratitude entry has been saved! 🤎"
            )

        else:

            st.warning(
                "Please fill in all three gratitude points."
            )

    if "gratitude_entries" in st.session_state:

        st.subheader("📖 Previous Gratitude Entries")

        for entry in reversed(
            st.session_state.gratitude_entries
        ):

            with st.expander("🌷 " + entry["Date"]):

                st.write("💗", entry["Grateful for"])
                st.write("🌸", entry["I appreciate"])
                st.write("✨", entry["Made me smile"])

    # -------------------------------------
    # GUIDED MEDITATION
    # -------------------------------------

    st.divider()

    st.subheader("🧘 Guided Meditation")

    st.write(
        "Relax your mind and take a peaceful break."
    )

    components.html("""
    <div style="
        text-align:center;
        background:#F5E8DC;
        padding:25px;
        border-radius:20px;
        color:#704B3A;
        font-family:Arial;
    ">

        <h2>🌸 Find Your Inner Peace</h2>

        <p>Choose your meditation duration</p>

        <select id="meditationDuration"
            style="padding:10px; border-radius:8px;">

            <option value="60">1 Minute</option>
            <option value="180">3 Minutes</option>
            <option value="300">5 Minutes</option>

        </select>

        <h1 id="meditationTimer" style="font-size:45px;">
            01:00
        </h1>

        <p id="meditationMessage">
            Take a deep breath and relax 🤎
        </p>

        <button onclick="startMeditation()">▶ Start</button>
        <button onclick="pauseMeditation()">⏸ Pause</button>
        <button onclick="resetMeditation()">↻ Reset</button>

    </div>

    <script>
    let meditationTotal = 60;
    let meditationRemaining = 60;
    let meditationInterval = null;

    function displayMeditationTime() {

        let min = Math.floor(meditationRemaining / 60);
        let sec = meditationRemaining % 60;

        document.getElementById("meditationTimer").innerText =
            String(min).padStart(2, "0") + ":" +
            String(sec).padStart(2, "0");
    }

    document.getElementById("meditationDuration")
        .addEventListener("change", function() {

            pauseMeditation();

            meditationTotal = Number(this.value);
            meditationRemaining = meditationTotal;

            document.getElementById("meditationMessage").innerText =
                "Take a deep breath and relax 🤎";

            displayMeditationTime();
        });

    function startMeditation() {

        if (
            meditationInterval !== null ||
            meditationRemaining <= 0
        ) {
            return;
        }

        document.getElementById("meditationMessage").innerText =
            "Breathe slowly. Let your thoughts settle 🌿";

        meditationInterval = setInterval(function() {

            meditationRemaining--;

            displayMeditationTime();

            if (meditationRemaining <= 0) {

                pauseMeditation();

                document.getElementById("meditationMessage").innerText =
                    "✨ Meditation complete! Well done. ✨";
            }

        }, 1000);
    }

    function pauseMeditation() {

        clearInterval(meditationInterval);
        meditationInterval = null;
    }

    function resetMeditation() {

        pauseMeditation();

        meditationRemaining = meditationTotal;

        displayMeditationTime();

        document.getElementById("meditationMessage").innerText =
            "Take a deep breath and relax 🤎";
    }

    displayMeditationTime();
    </script>
    """, height=380)


# -----------------------------------------
# ANALYTICS PAGE
# -----------------------------------------

elif menu == "Analytics":

    st.header("📊 Wellness Analytics")

    st.write(
        "Track your mental wellness progress over time."
    )

    # Assessment history
    if "assessment_history" not in st.session_state:
        st.session_state.assessment_history = []

    history = st.session_state.assessment_history

    st.subheader("📈 Assessment Overview")

    if history:

        df = pd.DataFrame(history)

        latest = df.iloc[-1]

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Stress",
            f"{latest['Stress']}/10"
        )

        col2.metric(
            "Anxiety",
            f"{latest['Anxiety']}/10"
        )

        col3.metric(
            "Low Mood",
            f"{latest['Low Mood']}/10"
        )

        st.subheader("Your Wellness Trends")

        fig = px.line(
            df,
            x="Date",
            y=["Stress", "Anxiety", "Low Mood"],
            markers=True,
            title="Stress, Anxiety and Low Mood Over Time"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.subheader("Assessment History")

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info(
            "No assessment data available yet. "
            "Complete your Mental Health Assessment "
            "to see your wellness analytics here."
        )

    # Mood tracking overview
    st.divider()

    st.subheader("🌸 Mood Tracking Overview")

    if (
        "mood_history" in st.session_state
        and st.session_state.mood_history
    ):

        mood_df = pd.DataFrame(
            st.session_state.mood_history
        )

        latest_mood = mood_df.iloc[-1]["Mood"]

        st.write("Your latest recorded mood:")

        st.success(latest_mood)

        st.subheader("📖 Mood History")

        st.dataframe(
            mood_df,
            use_container_width=True,
            hide_index=True
        )

        st.subheader("📊 Mood Distribution")

        mood_counts = mood_df["Mood"].value_counts()

        fig = px.pie(
            values=mood_counts.values,
            names=mood_counts.index,
            title="Your Mood Distribution"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    else:

        st.info(
            "No mood has been recorded yet. "
            "Visit Mood Tracker and save your mood "
            "to see analytics."
        )


# -----------------------------------------
# MY PROFILE PAGE
# -----------------------------------------


# -----------------------------------------
# MY PROFILE - PERSONAL & HEALTH PROFILE
# -----------------------------------------

elif menu == "My Profile":

    st.title("👤 My Profile")

    user = st.session_state.user

    st.write(
        f"Welcome, {user['name']}! Manage your personal "
        "and wellness information here. 🤎"
    )

    # Load saved profile
    profile = get_user_profile(user["id"])

    st.divider()

    # PERSONAL INFORMATION
    st.subheader("🌸 Personal Information")

    st.text_input(
        "Full Name",
        value=user["name"],
        disabled=True
    )

    st.text_input(
        "Email Address",
        value=user["email"],
        disabled=True
    )

    gender_options = [
        "Prefer not to say",
        "Female",
        "Male",
        "Other"
    ]

    saved_gender = profile.get("gender")

    gender_index = (
        gender_options.index(saved_gender)
        if saved_gender in gender_options else 0
    )

    with st.form("health_profile_form"):

        age = st.number_input(
            "Age",
            min_value=0,
            max_value=120,
            value=int(profile.get("age") or 0)
        )

        dob = st.text_input(
            "Date of Birth (YYYY-MM-DD)",
            value=profile.get("dob") or "",
            placeholder="Example: 2004-05-12"
        )

        gender = st.selectbox(
            "Gender",
            gender_options,
            index=gender_index
        )

        height = st.number_input(
            "Height (cm)",
            min_value=0.0,
            max_value=250.0,
            value=float(profile.get("height") or 0.0),
            step=0.5
        )

        weight = st.number_input(
            "Weight (kg)",
            min_value=0.0,
            max_value=300.0,
            value=float(profile.get("weight") or 0.0),
            step=0.5
        )

        st.divider()

        # MEDICAL INFORMATION
        st.subheader("❤️ Medical Information")

        medications = st.text_area(
            "Ongoing Medications",
            value=profile.get("medications") or "",
            placeholder="Medicine name and dosage, if applicable."
        )

        blood_pressure = st.text_input(
            "Blood Pressure (BP)",
            value=profile.get("blood_pressure") or "",
            placeholder="Example: 120/80, if known"
        )

        diabetes_options = [
            "Not specified",
            "Yes",
            "No",
            "Prefer not to say"
        ]

        saved_diabetes = profile.get("diabetes")

        diabetes_index = (
            diabetes_options.index(saved_diabetes)
            if saved_diabetes in diabetes_options else 0
        )

        diabetes = st.selectbox(
            "Diabetes",
            diabetes_options,
            index=diabetes_index
        )

        medical_conditions = st.text_area(
            "Other Medical Conditions",
            value=profile.get("medical_conditions") or "",
            placeholder="Mention any conditions you want to record."
        )

        allergies = st.text_area(
            "Allergies",
            value=profile.get("allergies") or "",
            placeholder="Mention known allergies, if any."
        )

        st.divider()

        # WELLNESS INFORMATION
        st.subheader("🌿 Wellness Information")

        wellness_goals = st.text_area(
            "Personal Wellness Goals",
            value=profile.get("wellness_goals") or "",
            placeholder="Example: Better sleep, less stress, mindfulness."
        )

        sleep_routine = st.text_input(
            "Sleep Routine",
            value=profile.get("sleep_routine") or "",
            placeholder="Example: 11 PM to 7 AM"
        )

        exercise_habits = st.text_input(
            "Exercise Habits",
            value=profile.get("exercise_habits") or "",
            placeholder="Example: Walking, yoga, Pilates"
        )

        st.divider()

        submitted = st.form_submit_button(
            "💗 Save My Profile",
            use_container_width=True
        )

        if submitted:

            profile_data = {
                "age": age if age > 0 else None,
                "dob": dob.strip() or None,
                "gender": gender,
                "height": height if height > 0 else None,
                "weight": weight if weight > 0 else None,
                "medications": medications.strip(),
                "blood_pressure": blood_pressure.strip(),
                "diabetes": diabetes,
                "medical_conditions": medical_conditions.strip(),
                "allergies": allergies.strip(),
                "wellness_goals": wellness_goals.strip(),
                "sleep_routine": sleep_routine.strip(),
                "exercise_habits": exercise_habits.strip()
            }

            success, message = save_user_profile(
                user["id"],
                profile_data
            )

            if success:
                st.success(message)
            else:
                st.error(message)

    st.divider()

    st.caption(
        "Your health information is optional. MindCare AI "
        "does not diagnose medical conditions or recommend "
        "changes to prescribed medication."
    )

# -----------------------------------------
# CUSTOM CSS
# -----------------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #F5EFE6;
}

[data-testid="stSidebar"] {
    background-color: #E8D8C8;
}

h1, h2, h3 {
    color: #704B3A !important;
}

.hero {
    background: linear-gradient(
        120deg,
        #F3D8C2,
        #E8C2A8,
        #F8E9DC
    );

    padding: 35px;
    border-radius: 24px;
    margin-bottom: 25px;
    border: 1px solid #D9BDA8;
    box-shadow: 0 5px 18px rgba(112, 75, 58, 0.10);
}

[data-testid="stImage"] img {
    border-radius: 20px;
    box-shadow: 0 5px 15px rgba(112, 75, 58, 0.12);
}

.feature-card {
    background-color: #FFFFFF;
    padding: 24px;
    border-radius: 16px;
    border: 1px solid #E8D8C8;
    min-height: 145px;
    margin-bottom: 15px;
}

.stButton button {
    background-color: #B96F50;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 10px 20px;
}

.stButton button:hover {
    background-color: #96543D;
    color: white;
}

[data-testid="stMetric"] {
    background-color: #FFFFFF;
    padding: 18px;
    border-radius: 14px;
    border: 1px solid #E8D8C8;
}

.stTextInput input,
.stTextArea textarea {
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


st.success("Small steps can make a difference! 🤎")