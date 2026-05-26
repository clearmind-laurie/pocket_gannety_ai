import streamlit as st
import pandas as pd

emotion_keywords = {
    "anxiety": [
        "anxious", "anxiety", "nervous", "panic", "panicky",
        "worried", "worry", "overthinking", "overthink",
        "scared", "fear", "afraid", "uneasy", "on edge",
        "spiraling", "racing thoughts"
    ],

    "stress": [
        "stressed", "stress", "pressure", "overloaded",
        "too much", "overwhelmed", "swamped", "buried",
        "tense", "strained", "under pressure"
    ],

    "fatigue": [
        "tired", "exhausted", "drained", "burned out",
        "burnt out", "worn out", "no energy", "low energy",
        "heavy", "fatigued", "sleepy", "crashed"
    ],

    "sadness": [
        "sad", "depressed", "empty", "lonely", "alone",
        "grief", "grieving", "hurt", "heartbroken",
        "hopeless", "discouraged", "down", "low"
    ],

    "anger": [
        "angry", "mad", "frustrated", "irritated",
        "annoyed", "resentful", "rage", "furious",
        "fed up", "bitter"
    ],

    "shame": [
        "ashamed", "shame", "embarrassed", "guilty",
        "not good enough", "worthless", "failure",
        "stupid", "inadequate"
    ],

    "hope": [
        "hopeful", "hope", "trying", "ready",
        "motivated", "encouraged", "possible",
        "learning", "progress", "growth"
    ],

    "positive": [
        "proud", "grateful", "happy", "calm",
        "peaceful", "good", "better", "excited",
        "relieved", "strong", "confident"
    ]
}
def detect_emotion_keywords(text):
    text = text.lower()

    detected = []

    for emotion, words in emotion_keywords.items():
        for word in words:
            if word in text:
                detected.append(emotion)

    if len(detected) == 0:
        return "no keyword match"

    return ", ".join(set(detected))

st.set_page_config(
    page_title="Pocket Gannety",
    page_icon="🌊",
    layout="wide"
)

st.title("🌊 Pocket Gannety 1.0")
st.subheader("Human-Centered AI Recovery Companion")

st.info(
    "Welcome back. Gannety is here for reflection, pattern awareness, and one gentle next step at a time."
)

# Load data
prompts = pd.read_csv("gannety_foundation.csv")
reflections = pd.read_csv("gannety_reflection_log.csv")

# Convert scores to numbers
reflections["mood_score"] = pd.to_numeric(reflections["mood_score"])
reflections["energy_score"] = pd.to_numeric(reflections["energy_score"])

# Dashboard metrics
avg_mood = reflections["mood_score"].mean()
avg_energy = reflections["energy_score"].mean()
top_category = reflections["category"].value_counts().idxmax()
total_reflections = len(reflections)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Average Mood", f"{avg_mood:.2f}")
col2.metric("Average Energy", f"{avg_energy:.2f}")
col3.metric("Most Active Category", top_category)
col4.metric("Total Reflections", total_reflections)

st.divider()
st.header("📊 Dashboard")

# Dashboard charts
st.divider()
st.header("Gannety Dashboard")

st.line_chart(reflections["mood_score"])
st.caption("Mood Trend")

st.line_chart(reflections["energy_score"])
st.caption("Energy Trend")

category_counts = reflections["category"].value_counts()
st.bar_chart(category_counts)
st.caption("Reflection Categories")

# Emotion Insight Summary

most_common_emotion = reflections["detected_emotion"].value_counts().idxmax()


if most_common_emotion == "anxiety":

    st.warning(
        "Gannety notices anxiety-related patterns appearing most frequently recently."
    )

elif most_common_emotion == "fatigue":

    st.warning(
        "Gannety notices emotional exhaustion patterns appearing frequently."
    )

elif most_common_emotion == "sadness":

    st.info(
        "Gannety notices sadness-related emotional processing patterns."
    )

elif most_common_emotion == "positive":

    st.success(
        "Gannety notices positive emotional language appearing more frequently."
    )

else:

    st.info(
        "Gannety is continuing to observe emotional patterns over time."
    )

# Reflection form
st.divider()
st.header("📝 Reflection Check-In")

category = st.selectbox(
    "Choose a reflection category:",
    prompts["category"].unique()
)

filtered = prompts[prompts["category"] == category]
prompt_row = filtered.sample(1).iloc[0]

st.write("### Gannety asks:")
st.info(prompt_row["prompt"])

user_response = st.text_area("Your response:")

mood_score = st.slider("Mood score", 1, 10, 5)
energy_score = st.slider("Energy score", 1, 10, 5)

# Save reflection
if st.button("Save Reflection"):

    detected_emotion = detect_emotion_keywords(user_response)

    new_entry = {
        "detected_emotion": detected_emotion,
        "timestamp": pd.Timestamp.now(),
        "category": prompt_row["category"],
        "prompt": prompt_row["prompt"],
        "intent": prompt_row["intent"],
        "feature_type": prompt_row["feature_type"],
        "game_element": prompt_row["game_element"],
        "tone": prompt_row["tone"],
        "user_response": user_response,
        "mood_score": mood_score,
        "energy_score": energy_score
    }

    # Contextual Memory Intelligence

recent_mood_avg = reflections["mood_score"].tail(5).mean()

older_mood_avg = reflections["mood_score"].head(5).mean()

st.subheader("Mood Trend Insight")

if recent_mood_avg > older_mood_avg:

    st.success(
        "Gannety notices emotional improvement trends over recent reflections."
    )

elif recent_mood_avg < older_mood_avg:

    st.warning(
        "Gannety notices increased emotional strain compared to earlier reflections."
    )

else:

    st.info(
        "Gannety notices relatively stable emotional patterns over time."
    )

recent_energy_avg = reflections["energy_score"].tail(5).mean()
older_energy_avg = reflections["energy_score"].head(5).mean()

st.subheader("Energy Trend Insight")

if recent_energy_avg > older_energy_avg:
    st.success("Gannety notices energy improvement over recent reflections.")

elif recent_energy_avg < older_energy_avg:
    st.warning("Gannety notices energy may be lower recently.")

else:
    st.info("Gannety notices relatively stable energy patterns.")

    recent_detected = reflections["detected_emotion"].tail(5)

    anxiety_count = recent_detected.astype(str).str.contains("anxiety").sum()

    fatigue_count = recent_detected.astype(str).str.contains("fatigue").sum()

    if anxiety_count >= 3:

        st.warning(
            "Gannety notices repeated anxiety-related patterns across recent reflections."
        )

    if fatigue_count >= 3:

        st.warning(
            "Gannety notices repeated fatigue-related patterns recently. "
            "Recovery pacing may be important."
        )

    reflections = pd.concat(
        [reflections, pd.DataFrame([new_entry])],
        ignore_index=True
    )

    reflections.to_csv(
        "gannety_reflection_log.csv",
        index=False
    )

    st.success("Reflection saved. Gannety remembers this check-in.")

    detected_emotion = detect_emotion_keywords(user_response)

    st.write("### Gannety noticed:")
    st.info(f"Detected emotional language: {detected_emotion}")

    # NLP Emotional Support Responses

    if "fatigue" in detected_emotion:

        st.warning(
            "Gannety notices signs of emotional exhaustion. "
            "Recommendation: reduce pressure and prioritize recovery."
        )

    elif "anxiety" in detected_emotion:

        st.warning(
            "Gannety notices anxiety-related language. "
            "Recommendation: grounding, slower pacing, and nervous system care may help."
        )

    elif "sadness" in detected_emotion:

        st.info(
            "Gannety notices sadness-related language. "
            "Recommendation: gentle self-support and emotional safety matter right now."
        )

    elif "positive" in detected_emotion:

        st.success(
            "Gannety notices positive emotional language. "
            "This may be a good moment to reinforce supportive habits."
        )

    if mood_score <= 4 and energy_score <= 4:
        st.warning(
            "Gannety notices lower mood and energy levels. "
            "Recommendation: reduce pressure and focus on grounding or rest."
        )

    elif category == "nervous_system":
        st.info(
            "Gannety notices nervous system activation. "
            "Recommendation: slower pacing, hydration, and reduced stimulation."
        )

    elif category == "habit_awareness":
        st.info(
            "Gannety notices habit pattern work. "
            "Recommendation: focus on one small repeatable supportive action."
        )

    elif category == "recovery_support":
        st.info(
            "Gannety notices recovery-focused reflection. "
            "Recommendation: prioritize support systems and reduce unnecessary pressure."
        )

    elif category == "trigger_identifier":
        st.info(
            "Gannety notices trigger processing. "
            "Recommendation: focus on emotional safety first, then reflect on the pattern."
        )

    elif category == "game_progress" and energy_score <= 5:
        st.info(
            "Gannety suggests reducing the difficulty of today's quest. "
            "Smaller progress still counts."
        )

    elif mood_score >= 7:
        st.success(
            "Gannety notices stronger emotional stability. "
            "This may be a good time to reinforce supportive routines."
        )

    else:
        st.info("Gannety recommends one gentle next step today.")

# Recent reflections
st.divider()
st.header("Recent Reflections")

search_term = st.text_input("Search reflections")

if search_term:
    filtered_reflections = reflections[
        reflections["user_response"].str.contains(search_term, case=False, na=False)
    ]

    st.dataframe(filtered_reflections.tail(10))

else:
    st.dataframe(reflections.tail(10))

recent_reflections = reflections.tail(5)

st.dataframe(
    recent_reflections[
        [
            "timestamp",
            "category",
            "user_response",
            "mood_score",
            "energy_score"
        ]
    ],
    use_container_width=True
)

# Memory recall
st.divider()
st.header("🧠 Memory Recall")
top_categories = reflections["category"].value_counts().head(3)

st.write("### Most Active Reflection Categories")
st.write(top_categories)

if "detected_emotion" in reflections.columns:

    st.subheader("Detected Emotion Patterns")

    emotion_counts = reflections["detected_emotion"].value_counts()

    st.bar_chart(emotion_counts)

    st.caption("Detected emotional language from saved reflections.")

low_mood = reflections[reflections["mood_score"] <= 4]

st.write("### Recent Lower Mood Reflections")

if "detected_emotion" in reflections.columns:

    most_common_emotion = reflections["detected_emotion"].value_counts().idxmax()

    st.subheader("Gannety Emotional Insight")

    if most_common_emotion == "anxiety":
        st.warning("Gannety notices anxiety-related language appearing often.")

    elif most_common_emotion == "stress":
        st.warning("Gannety notices stress-related language appearing often.")

    elif most_common_emotion == "fatigue":
        st.warning("Gannety notices fatigue-related language appearing often.")

    elif most_common_emotion == "positive":
        st.success("Gannety notices positive emotional language appearing often.")

    else:
        st.info("Gannety is continuing to observe emotional patterns over time.")

if len(low_mood) > 0:
    st.dataframe(
        low_mood[
            [
                "timestamp",
                "category",
                "user_response",
                "mood_score"
            ]
        ].tail(3),
        use_container_width=True
    )
else:
    st.info("No lower mood reflections detected recently.")

# Insight summary
st.write("### Gannety Insight Summary")

if avg_mood < 5:
    st.warning(
        "Gannety notices lower emotional trends recently. "
        "Gentle pacing and grounding may help."
    )

elif avg_mood >= 7:
    st.success(
        "Gannety notices stronger emotional stability patterns recently."
    )

else:
    st.info("Gannety notices moderate emotional fluctuation patterns.")

# Daily quest
st.divider()
st.header("Daily Quest")

if avg_mood <= 4:
    st.error("Emotional Heat Level: High")

elif avg_mood <= 6:
    st.warning("Emotional Heat Level: Moderate")

else:
    st.success("Emotional Heat Level: Stable")

if avg_energy < 5:
    st.info("Today's quest: choose one low-energy supportive action.")

elif avg_mood < 5:
    st.info("Today's quest: do one grounding action before pushing forward.")

else:
    st.success("Today's quest: reinforce one supportive habit.")

# Progress system
st.divider()
st.header("Gannety Progress")

total_reflections = len(reflections)
xp = total_reflections * 10

st.metric("Reflection XP", xp)
st.progress(min(xp / 500, 1.0))

st.progress(min(xp / 500, 1.0))

st.divider()
st.caption(
    "Pocket Gannety is a reflective support tool, not a replacement for professional care or emergency support."
)

st.divider()

st.caption(
    "Pocket Gannety 1.0 — Human-Centered AI Recovery Companion | Laurie Baldwin • The Clear Mind Project"
)