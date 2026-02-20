import streamlit as st
import pandas as pd
import numpy as np
from collections import Counter
from datetime import datetime

st.set_page_config(page_title="Behavioral Habit Pattern Miner", page_icon="📊")

st.title("📊 Behavioral Habit Pattern Miner")
st.write("Upload your 30-day activity log → detect productivity patterns → get schedule suggestions.")

st.markdown("""
### 📂 CSV Format Example
date,time,activity,category  
2026-01-01,09:00,Study Physics,Productive  
2026-01-01,12:00,Instagram,Unproductive  
2026-01-01,15:00,Gym,Neutral  
""")

uploaded_file = st.file_uploader("Upload Activity Log CSV", type=["csv"])

# ---------------- PATTERN ANALYSIS ----------------
def analyze_patterns(df):
    df["datetime"] = pd.to_datetime(df["date"] + " " + df["time"])
    df["hour"] = df["datetime"].dt.hour
    df["weekday"] = df["datetime"].dt.day_name()

    productive_hours = df[df["category"] == "Productive"]["hour"]
    unproductive_hours = df[df["category"] == "Unproductive"]["hour"]

    best_hour = productive_hours.mode()[0] if not productive_hours.empty else None
    worst_hour = unproductive_hours.mode()[0] if not unproductive_hours.empty else None

    productive_day = df[df["category"] == "Productive"]["weekday"].mode()
    productive_day = productive_day[0] if not productive_day.empty else None

    return best_hour, worst_hour, productive_day

def generate_suggestions(best_hour, worst_hour, productive_day):
    tips = []

    if best_hour is not None:
        tips.append(f"✅ Your peak productivity is around **{best_hour}:00 hrs**. Schedule important tasks here.")

    if worst_hour is not None:
        tips.append(f"⚠️ You are often distracted around **{worst_hour}:00 hrs**. Avoid social media at this time.")

    if productive_day is not None:
        tips.append(f"📅 You are most productive on **{productive_day}**. Plan deep work sessions on this day.")

    tips.append("🧠 Try 90-minute deep work sessions followed by 20-minute breaks.")
    tips.append("📵 Keep phone in another room during productive hours.")
    tips.append("🌙 Sleep at consistent time to stabilize productivity cycles.")

    return tips

# ---------------- MAIN ----------------
if uploaded_file:
    df = pd.read_csv(uploaded_file)

    required_cols = {"date", "time", "activity", "category"}
    if not required_cols.issubset(df.columns):
        st.error("CSV must contain: date, time, activity, category")
    else:
        st.success("File Uploaded Successfully!")

        best_hour, worst_hour, productive_day = analyze_patterns(df)

        st.subheader("📈 Detected Patterns")

        if best_hour:
            st.write(f"Peak Productivity Hour: **{best_hour}:00**")
        if worst_hour:
            st.write(f"Most Distracting Hour: **{worst_hour}:00**")
        if productive_day:
            st.write(f"Most Productive Day: **{productive_day}**")

        st.subheader("🧠 Schedule Suggestions")
        tips = generate_suggestions(best_hour, worst_hour, productive_day)
        for t in tips:
            st.write(t)

        st.subheader("📊 Category Distribution")
        st.bar_chart(df["category"].value_counts())

else:
    st.info("Upload a CSV to begin analysis.")

st.caption("Built for Hackathon Practice 🚀")