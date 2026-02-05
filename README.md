# EcoEcho Global 🌍

An AI-powered Carbon Footprint Tracker for daily life using Audio and Vision analysis.

## Features
- **Voice Tracker:** Detects activities like "Driving", "Cooking", "Recycling" using Whisper.
- **AR Scanner:** Simulates CO2 "Auras" on objects (Food, Waste, Tools) via Camera.
- **Gamification:** Earn generic Ranks (Seedling -> Forest Guardian), Leaderboards, and Daily Quests.
- **Global:** Suitable for any region, tracking universal carbon factors.

## Setup
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
   *Note: You need `ffmpeg` installed for audio processing.*

2. Run the App:
   ```bash
   streamlit run app.py
   ```

## Demo Flow
1. **Activity Log:** Go to the tab, record yourself saying **"I am driving my car"** or **"I am eating a salad"**.
   - Result: CO2 Impact calculated, Points added/deducted.
2. **AR Scanner:** Open the tab, allow camera access.
   - Result: See Red/Green circles overlaid on objects (Simulated).
3. **Dashboard:** Check your rank on the "Global Eco Warriors" leaderboard.

## Tech Stack
- Python, Streamlit
- OpenAI Whisper (Speech-to-Text)
- OpenCV & MediaPipe (Vision)
