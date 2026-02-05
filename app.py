import streamlit as st
import pandas as pd
import plotly.express as px
import os
from streamlit_webrtc import webrtc_streamer, VideoTransformerBase

# Import Modules
from modules import utils, game, audio, vision

# --- PAGE CONFIG ---
st.set_page_config(
    page_title="EcoEcho Global",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

utils.load_css()
st.title(utils.TEXT["app_title"])

# --- SIDEBAR & GAMIFICATION ---
gamification = game.GamificationEngine()
st.sidebar.image("https://img.icons8.com/color/96/000000/sprout.png", width=100)
st.sidebar.markdown(f"## Score: {gamification.get_score()} pts")
st.sidebar.markdown(f"**Rank:** {gamification.get_rank()}")
st.sidebar.progress(min(1.0, gamification.get_score() / 3000))

menu = st.sidebar.radio("Navigation", ["Dashboard 📊", "Activity Log 🎤", "AR Scanner 📱", "Quests 🛡️"])

# --- DASHBOARD ---
if menu == "Dashboard 📊":
    st.markdown(f"## {utils.TEXT['welcome']}")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total CO2 Saved", "15.4 kg", "12%")
    with col2:
        st.metric("Eco Actions", "42", "+5")
    with col3:
        st.metric("Trees Equivalent", "0.5", "Same")
        
    st.markdown("### Weekly Trend")
    # Dummy data for chart
    df = pd.DataFrame({
        "Day": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
        "CO2 (kg)": [1.5, 1.2, 0.8, 1.1, 0.5, 0.3, 0.4]
    })
    fig = px.bar(df, x="Day", y="CO2 (kg)", color="CO2 (kg)", color_continuous_scale="Teal")
    st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("### Leaderboard")
    leaderboard = gamification.render_leaderboard()
    st.dataframe(leaderboard, use_container_width=True)

# --- ACTIVITY LOG ---
elif menu == "Activity Log 🎤":
    st.header("Voice Activity Tracker")
    st.info("Record sounds like 'Driving a car', 'Recycling', or 'Cooking'.")
    
    # New Audio Input Feature
    audio_value = st.audio_input("Record Audio")
    
    if audio_value:
        st.success("Audio Recorded! Processing...")
        
        # Save temp file for Whisper
        with open("temp_audio.wav", "wb") as f:
            f.write(audio_value.read())
            
        # Process
        with st.spinner("Analyzing sound patterns..."):
            result = audio.process_audio("temp_audio.wav")
            
        # Display Result
        st.markdown(f"### 🎙️ Detected: **{result['text']}**")
        
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Activity Idea", result['activity'].replace("_", " ").title())
        with col2:
            color = "inverse" if result['co2'] < 0.5 else "normal"
            st.metric("CO2 Impact", f"{result['co2']} kg", delta_color=color)
            
        # Contextual Tip
        tip = utils.get_co2_suggestion(result['activity'], result['co2'])
        st.warning(tip)
        
        # Gamification Trigger
        
        # Gamification Trigger
        if result['co2'] < 0.3:
            gamification.add_points(100, "Eco Action: " + result['activity'])
            st.balloons()
            st.success(f"Saved CO2! +100 Points added for {result['activity']}.")
        elif result['co2'] > 1.0:
            st.error("High Carbon Impact detected. Try to offset this!")

# --- AR SCANNER ---
elif menu == "AR Scanner 📱":
    st.header("AR Carbon Aura Scanner")
    st.markdown("Point your camera at food items or waste to see their Carbon Auras.")
    
    # WebRTC Streamer
    # Note: In a real deployment, we need STUN/TURN servers. Localhost works fine.
    # We use a trick to pass the processor class.
    
    from streamlit_webrtc import VideoTransformerBase

    # Create a wrapper for the processor to be compatible with streamlit-webrtc versions
    # For simplicity in this prototype, we define the callback logic directly or use the class
    
    webrtc_streamer(
        key="ar-scanner",
        video_frame_callback=vision.vision_processor.process,
        media_stream_constraints={"video": True, "audio": False},
        async_processing=True,
    )
    
    st.markdown("""
    **Legend:**
    - 🔴 **Red Aura:** High CO2 (Rice, Plastic)
    - 🟢 **Green Aura:** Low CO2 (Millets, Cloth)
    - 🔵 **Blue Aura:** Neutral
    """)

# --- QUESTS ---
elif menu == "Quests 🛡️":
    st.header("Daily Eco Quests")
    quests = gamification.get_daily_quests()
    
    for q in quests:
        col1, col2 = st.columns([3, 1])
        with col1:
            st.markdown(f"### {q['icon']} {q['task']}")
        with col2:
            if st.button(f"Claim +{q['reward']}", key=q['id']):
                gamification.add_points(q['reward'], "Quest Completed")
                st.success("Quest Complete!")
                st.rerun()

# --- FOOTER ---
st.sidebar.markdown("---")
st.sidebar.caption("EcoEcho v2.0 | Global Edition")
