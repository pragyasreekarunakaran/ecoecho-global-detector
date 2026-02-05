import streamlit as st

# --- KERALA LOCALIZATION & CONSTANTS ---

CO2_IMPACT = {
    "carbon_high": 1.5,
    "carbon_medium": 0.8,
    "carbon_low": 0.2,
    "carbon_neutral": 0.0,
    
    # Specifics mapped to categories
    "driving_car": 1.2,
    "public_transport": 0.3,
    "cycling": 0.0,
    "walking": 0.0,
    
    "meat_meal": 2.5,
    "plant_meal": 0.5,
    
    "plastic_waste": 0.5,
    "recycling": -0.2, # Negative for savings/offset logic if needed
}

# Localization Dictionary (Generic / Global)
TEXT = {
    "app_title": "EcoEcho Global 🌍",
    "welcome": "Welcome! Let's track your Carbon Footprint.",
    "warning_high_co2": "Warning: High Carbon Impact detected. Consider an eco-friendly alternative.",
    "success_low_co2": "Great Choice! You are saving CO2.",
    "leaderboard_title": "Global Eco Warriors",
    "badges": {
        "beginner": "Seedling 🌱",
        "intermediate": "Sapling 🌿",
        "expert": "Forest Guardian 🌳"
    }
}

def load_css():
    st.markdown("""
        <style>
        .stApp {
            background: linear-gradient(to right, #1a2980, #26d0ce);
            color: white;
        }
        .big-font {
            font-size: 24px !important;
            font-weight: bold;
        }
        .success-text {
            color: #00ff00;
            font-weight: bold;
        }
        .warning-text {
            color: #ffaa00;
            font-weight: bold;
        }
        .card {
            background-color: rgba(255, 255, 255, 0.1);
            padding: 20px;
            border-radius: 10px;
            backdrop-filter: blur(10px);
            margin-bottom: 10px;
            border: 1px solid rgba(255, 255, 255, 0.2);
        }
        </style>
    """, unsafe_allow_html=True)

def get_co2_suggestion(activity, co2_val):
    activity = activity.lower()
    if "meat" in activity or "high" in activity:
         return f"High Carbon ({co2_val}kg). Try a plant-based alternative to save CO2! 🥗"
    if "car" in activity or "drive" in activity:
        return f"Driving detected. Public transport or cycling saves significant CO2! 🚲"
    if "plastic" in activity:
        return "Avoid single-use plastics. Use a reusable bottle or bag next time! ♻️"
    
    if co2_val < 0.3:
        return "Excellent! You are keeping your footprint low."
        
    return "Track every action to make a difference."
