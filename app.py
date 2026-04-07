import streamlit as st
import pandas as pd

# Title
st.title("😴 Student Sleep Analyzer")

# Input Section
name = st.text_input("Enter Student Name")
sleep_time = st.number_input("Sleep Time (0–24)", min_value=0.0, max_value=24.0)
wake_time = st.number_input("Wake Time (0–24)", min_value=0.0, max_value=24.0)

# Function to calculate sleep
def calculate_sleep(sleep_time, wake_time):
    if wake_time >= sleep_time:
        return wake_time - sleep_time
    else:
        return (24 - sleep_time) + wake_time

# Button Action
if st.button("Analyze Sleep"):

    hours = calculate_sleep(sleep_time, wake_time)

    st.subheader(f"👤 Student: {name}")
    st.write(f"🕒 Total Sleep Hours: {hours}")

    # Sleep Quality
    if hours < 6:
        st.error("❌ Poor Sleep (Less than 6 hours)")
        quality = "Poor"
    elif 6 <= hours <= 8:
        st.success("✅ Good Sleep (6–8 hours)")
        quality = "Good"
    else:
        st.warning("⚠️ Oversleeping (More than 8 hours)")
        quality = "Excellent"

    st.write(f"📊 Sleep Quality: *{quality}*")

    # Recommendations
    st.subheader("💡 Recommendations")
    if hours < 6:
        st.write("- Try to sleep earlier")
        st.write("- Avoid mobile before bed")
        st.write("- Maintain fixed sleep schedule")
    elif hours > 8:
        st.write("- Avoid oversleeping")
        st.write("- Stay active during the day")
    else:
        st.write("- Keep maintaining your routine 👍")

    # Sample Weekly Data for Graph
    data = {
        "Day": ["Mon", "Tue", "Wed", "Thu", "Fri"],
        "Sleep Hours": [6, 7, 5, 8, 7]
    }

    df = pd.DataFrame(data)

    st.subheader("📈 Weekly Sleep Pattern")
    st.line_chart(df.set_index("Day"))